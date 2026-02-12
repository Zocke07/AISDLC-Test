"""
ZTEA Inference Server — TorchServe Handler for CIFAR-10 ResNet-18
=================================================================
Custom handler for TorchServe that serves CIFAR-10 classification.
"""

import io
import json
import logging
import os

import torch
import torch.nn as nn
from PIL import Image
from torchvision import models, transforms
from ts.torch_handler.base_handler import BaseHandler

logger = logging.getLogger(__name__)

CIFAR10_CLASSES = [
    "airplane", "automobile", "bird", "cat", "deer",
    "dog", "frog", "horse", "ship", "truck"
]


class CIFAR10Handler(BaseHandler):
    """TorchServe handler for CIFAR-10 ResNet-18 inference."""

    def __init__(self):
        super().__init__()
        self.transform = transforms.Compose([
            transforms.Resize((32, 32)),
            transforms.ToTensor(),
            transforms.Normalize(
                (0.4914, 0.4822, 0.4465),
                (0.2023, 0.1994, 0.2010)
            ),
        ])

    def initialize(self, context):
        """Load model and verify integrity."""
        self.manifest = context.manifest
        properties = context.system_properties
        model_dir = properties.get("model_dir")

        # Load model
        self.model = models.resnet18(weights=None, num_classes=10)
        self.model.conv1 = nn.Conv2d(3, 64, kernel_size=3, stride=1, padding=1, bias=False)
        self.model.maxpool = nn.Identity()

        model_path = os.path.join(model_dir, "resnet18_cifar10.pt")
        state_dict = torch.load(model_path, map_location="cpu", weights_only=True)
        self.model.load_state_dict(state_dict)
        self.model.eval()

        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(self.device)

        logger.info(f"Model loaded from {model_path} on {self.device}")

    def preprocess(self, data):
        """Preprocess input images."""
        images = []
        for row in data:
            image = row.get("data") or row.get("body")
            if isinstance(image, (bytes, bytearray)):
                image = Image.open(io.BytesIO(image)).convert("RGB")
            else:
                raise ValueError(f"Unsupported input type: {type(image)}")
            images.append(self.transform(image))
        return torch.stack(images).to(self.device)

    def inference(self, data):
        """Run inference."""
        with torch.no_grad():
            outputs = self.model(data)
            probabilities = torch.nn.functional.softmax(outputs, dim=1)
        return probabilities

    def postprocess(self, inference_output):
        """Format predictions."""
        results = []
        for probs in inference_output:
            top5_probs, top5_indices = torch.topk(probs, 5)
            result = {
                "predictions": [
                    {
                        "class": CIFAR10_CLASSES[idx.item()],
                        "probability": prob.item()
                    }
                    for prob, idx in zip(top5_probs, top5_indices)
                ]
            }
            results.append(result)
        return results
