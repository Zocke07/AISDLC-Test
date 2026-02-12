"""
ZTEA Training Script — ResNet-18 on CIFAR-10
============================================
PyTorch training with MLflow experiment tracking.
Designed to run as a Kubernetes Job with GPU acceleration.
"""

import hashlib
import json
import os
import sys
import time
from pathlib import Path

import mlflow
import mlflow.pytorch
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, models, transforms


def get_config() -> dict:
    """Load training configuration from environment variables."""
    return {
        "dataset_path": os.environ.get("DATASET_PATH", "./data/cifar10"),
        "model_output_path": os.environ.get("MODEL_OUTPUT_PATH", "./models/output"),
        "mlflow_tracking_uri": os.environ.get("MLFLOW_TRACKING_URI", "http://localhost:5000"),
        "epochs": int(os.environ.get("EPOCHS", "50")),
        "batch_size": int(os.environ.get("BATCH_SIZE", "128")),
        "learning_rate": float(os.environ.get("LEARNING_RATE", "0.001")),
        "num_workers": int(os.environ.get("NUM_WORKERS", "4")),
        "experiment_name": os.environ.get("EXPERIMENT_NAME", "ztea-cifar10-resnet18"),
    }


def get_device() -> torch.device:
    """Detect available compute device."""
    if torch.cuda.is_available():
        device = torch.device("cuda")
        print(f"Using GPU: {torch.cuda.get_device_name(0)}")
        print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_mem / 1e9:.1f} GB")
    else:
        device = torch.device("cpu")
        print("WARNING: No GPU detected. Training will be slow.")
    return device


def get_data_loaders(config: dict) -> tuple[DataLoader, DataLoader]:
    """Create CIFAR-10 data loaders with standard augmentation."""
    transform_train = transforms.Compose([
        transforms.RandomHorizontalFlip(),
        transforms.RandomCrop(32, padding=4),
        transforms.ToTensor(),
        transforms.Normalize((0.4914, 0.4822, 0.4465), (0.2023, 0.1994, 0.2010)),
    ])

    transform_test = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.4914, 0.4822, 0.4465), (0.2023, 0.1994, 0.2010)),
    ])

    train_dataset = datasets.CIFAR10(
        root=config["dataset_path"],
        train=True,
        download=True,
        transform=transform_train,
    )

    test_dataset = datasets.CIFAR10(
        root=config["dataset_path"],
        train=False,
        download=True,
        transform=transform_test,
    )

    train_loader = DataLoader(
        train_dataset,
        batch_size=config["batch_size"],
        shuffle=True,
        num_workers=config["num_workers"],
        pin_memory=True,
    )

    test_loader = DataLoader(
        test_dataset,
        batch_size=config["batch_size"],
        shuffle=False,
        num_workers=config["num_workers"],
        pin_memory=True,
    )

    return train_loader, test_loader


def create_model() -> nn.Module:
    """Create ResNet-18 adapted for CIFAR-10 (10 classes, 32x32 input)."""
    model = models.resnet18(weights=None, num_classes=10)
    # Adapt first conv layer for 32x32 input (instead of 224x224)
    model.conv1 = nn.Conv2d(3, 64, kernel_size=3, stride=1, padding=1, bias=False)
    model.maxpool = nn.Identity()  # Remove maxpool for small images
    return model


def train_epoch(model, loader, criterion, optimizer, device) -> tuple[float, float]:
    """Train for one epoch. Returns (loss, accuracy)."""
    model.train()
    running_loss = 0.0
    correct = 0
    total = 0

    for inputs, targets in loader:
        inputs, targets = inputs.to(device), targets.to(device)
        optimizer.zero_grad()
        outputs = model(inputs)
        loss = criterion(outputs, targets)
        loss.backward()
        optimizer.step()

        running_loss += loss.item() * inputs.size(0)
        _, predicted = outputs.max(1)
        total += targets.size(0)
        correct += predicted.eq(targets).sum().item()

    return running_loss / total, correct / total


def evaluate(model, loader, criterion, device) -> tuple[float, float]:
    """Evaluate model. Returns (loss, accuracy)."""
    model.eval()
    running_loss = 0.0
    correct = 0
    total = 0

    with torch.no_grad():
        for inputs, targets in loader:
            inputs, targets = inputs.to(device), targets.to(device)
            outputs = model(inputs)
            loss = criterion(outputs, targets)

            running_loss += loss.item() * inputs.size(0)
            _, predicted = outputs.max(1)
            total += targets.size(0)
            correct += predicted.eq(targets).sum().item()

    return running_loss / total, correct / total


def compute_model_hash(model_path: str) -> str:
    """Compute SHA256 hash of model artifact for integrity verification."""
    sha256 = hashlib.sha256()
    with open(model_path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def main():
    config = get_config()
    device = get_device()

    print(f"Configuration: {json.dumps(config, indent=2)}")

    # MLflow setup
    mlflow.set_tracking_uri(config["mlflow_tracking_uri"])
    mlflow.set_experiment(config["experiment_name"])

    # Data
    train_loader, test_loader = get_data_loaders(config)
    print(f"Training samples: {len(train_loader.dataset)}")
    print(f"Test samples: {len(test_loader.dataset)}")

    # Model
    model = create_model().to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=config["learning_rate"])
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=config["epochs"])

    # Training loop with MLflow tracking
    with mlflow.start_run():
        mlflow.log_params(config)
        mlflow.log_param("device", str(device))
        mlflow.log_param("model", "resnet18-cifar10")

        start_time = time.time()
        best_acc = 0.0

        for epoch in range(config["epochs"]):
            train_loss, train_acc = train_epoch(model, train_loader, criterion, optimizer, device)
            test_loss, test_acc = evaluate(model, test_loader, criterion, device)
            scheduler.step()

            mlflow.log_metrics({
                "train_loss": train_loss,
                "train_acc": train_acc,
                "test_loss": test_loss,
                "test_acc": test_acc,
                "learning_rate": scheduler.get_last_lr()[0],
            }, step=epoch)

            print(f"Epoch {epoch+1}/{config['epochs']}: "
                  f"train_loss={train_loss:.4f} train_acc={train_acc:.4f} "
                  f"test_loss={test_loss:.4f} test_acc={test_acc:.4f}")

            if test_acc > best_acc:
                best_acc = test_acc

        training_time = time.time() - start_time
        mlflow.log_metric("training_time_seconds", training_time)
        mlflow.log_metric("best_test_accuracy", best_acc)

        # Save model
        output_dir = Path(config["model_output_path"])
        output_dir.mkdir(parents=True, exist_ok=True)
        model_path = output_dir / "resnet18_cifar10.pt"
        torch.save(model.state_dict(), model_path)

        # Compute and log model hash for integrity verification
        model_hash = compute_model_hash(str(model_path))
        mlflow.log_param("model_sha256", model_hash)

        # Save hash to file for downstream verification
        hash_path = output_dir / "model_hash.sha256"
        hash_path.write_text(f"{model_hash}  resnet18_cifar10.pt\n")

        # Log model artifact to MLflow
        mlflow.pytorch.log_model(model, "model")

        print(f"\nTraining complete:")
        print(f"  Best test accuracy: {best_acc:.4f}")
        print(f"  Training time: {training_time:.1f}s")
        print(f"  Model saved: {model_path}")
        print(f"  Model SHA256: {model_hash}")


if __name__ == "__main__":
    main()
