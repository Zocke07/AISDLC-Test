#!/bin/bash
# =============================================================================
# ZT-AISDLC Network Latency Simulator
# =============================================================================
# Simulates realistic WAN latency between Docker containers to model
# federated edge deployment over geographic distances.
#
# Master's Thesis: Integrating Zero-Trust Principles into AI SDLC
#                  for Federated Edge AI Systems
#
# RATIONALE:
# All containers run on a single workstation (localhost). Without artificial
# latency, inter-node communication is sub-millisecond. This script injects
# configurable network delay using Linux Traffic Control (tc) to simulate
# realistic edge-to-cloud and edge-to-edge latency.
#
# USAGE:
#   ./simulate_network_latency.sh enable   # Apply latency profiles
#   ./simulate_network_latency.sh disable  # Remove latency (restore baseline)
#   ./simulate_network_latency.sh status   # Show current latency settings
#
# LATENCY PROFILES (configurable via environment variables):
#   EDGE_TO_CLOUD_DELAY_MS  - Edge-to-cloud latency (default: 25ms)
#   EDGE_TO_EDGE_DELAY_MS   - Edge-to-edge latency (default: 15ms)
#   JITTER_MS               - Latency jitter ± (default: 5ms)
#
# NOTE: Requires 'tc' (iproute2) inside containers. The script installs it
# if missing. Containers must run with NET_ADMIN capability.
#
# REFERENCE: This approach is documented in the thesis as an artificial
# latency simulation. All latency measurements should be qualified as
# "with simulated WAN latency of Xms ± Yms" when this script is active.
# =============================================================================

set -e

# Configurable latency parameters
EDGE_TO_CLOUD_DELAY_MS="${EDGE_TO_CLOUD_DELAY_MS:-25}"
EDGE_TO_EDGE_DELAY_MS="${EDGE_TO_EDGE_DELAY_MS:-15}"
JITTER_MS="${JITTER_MS:-5}"

# Container names
CLOUD_GATEWAY="zt-cloud-gateway"
EDGE_GATEWAYS=("zt-edge-gateway-1" "zt-edge-gateway-2")

# All edge containers (gateways + LLM inference)
EDGE_CONTAINERS=(
    "zt-edge-gateway-1"
    "zt-edge-gateway-2"
    "zt-edge-ollama-1"
    "zt-edge-ollama-2"
)

install_tc_if_needed() {
    local container=$1
    # Check if tc is available
    if ! docker exec "$container" which tc > /dev/null 2>&1; then
        echo "  Installing iproute2 in $container..."
        docker exec "$container" apt-get update -qq > /dev/null 2>&1 || true
        docker exec "$container" apt-get install -y -qq iproute2 > /dev/null 2>&1 || true
    fi
}

apply_latency() {
    local container=$1
    local delay_ms=$2
    local jitter_ms=$3
    local description=$4

    install_tc_if_needed "$container"

    # Remove existing qdisc if present
    docker exec "$container" tc qdisc del dev eth0 root 2>/dev/null || true

    # Apply netem delay with jitter and normal distribution
    docker exec "$container" tc qdisc add dev eth0 root netem \
        delay "${delay_ms}ms" "${jitter_ms}ms" distribution normal

    echo "  ✓ $container: ${delay_ms}ms ± ${jitter_ms}ms ($description)"
}

remove_latency() {
    local container=$1
    docker exec "$container" tc qdisc del dev eth0 root 2>/dev/null || true
    echo "  ✓ $container: latency removed"
}

show_status() {
    local container=$1
    echo "  $container:"
    docker exec "$container" tc qdisc show dev eth0 2>/dev/null || echo "    (no qdisc or container not running)"
}

case "${1:-status}" in
    enable)
        echo ""
        echo "============================================================"
        echo "ZT-AISDLC Network Latency Simulation — ENABLING"
        echo "============================================================"
        echo ""
        echo "Configuration:"
        echo "  Edge-to-Cloud delay: ${EDGE_TO_CLOUD_DELAY_MS}ms ± ${JITTER_MS}ms"
        echo "  Edge-to-Edge delay:  ${EDGE_TO_EDGE_DELAY_MS}ms ± ${JITTER_MS}ms"
        echo ""

        # Apply edge-to-cloud latency on edge containers
        echo "Applying edge-to-cloud latency to edge containers..."
        for container in "${EDGE_CONTAINERS[@]}"; do
            if docker ps --format '{{.Names}}' | grep -q "^${container}$"; then
                apply_latency "$container" "$EDGE_TO_CLOUD_DELAY_MS" "$JITTER_MS" "edge-to-cloud"
            else
                echo "  ⚠ $container not running, skipping"
            fi
        done

        echo ""
        echo "Latency simulation ENABLED."
        echo "Run experiments now. All cross-node calls will incur simulated delay."
        echo ""
        echo "⚠ THESIS NOTE: When reporting results with simulated latency, state:"
        echo "  'Measurements include simulated WAN latency of ${EDGE_TO_CLOUD_DELAY_MS}ms ± ${JITTER_MS}ms'"
        echo ""
        ;;

    disable)
        echo ""
        echo "============================================================"
        echo "ZT-AISDLC Network Latency Simulation — DISABLING"
        echo "============================================================"
        echo ""

        for container in "${EDGE_CONTAINERS[@]}" "$CLOUD_GATEWAY"; do
            if docker ps --format '{{.Names}}' | grep -q "^${container}$"; then
                remove_latency "$container"
            else
                echo "  ⚠ $container not running, skipping"
            fi
        done

        echo ""
        echo "Latency simulation DISABLED. Network is back to localhost speed."
        echo ""
        ;;

    status)
        echo ""
        echo "============================================================"
        echo "ZT-AISDLC Network Latency Simulation — STATUS"
        echo "============================================================"
        echo ""

        for container in "${EDGE_CONTAINERS[@]}" "$CLOUD_GATEWAY"; do
            if docker ps --format '{{.Names}}' | grep -q "^${container}$"; then
                show_status "$container"
            else
                echo "  $container: NOT RUNNING"
            fi
        done
        echo ""
        ;;

    *)
        echo "Usage: $0 {enable|disable|status}"
        echo ""
        echo "Environment variables:"
        echo "  EDGE_TO_CLOUD_DELAY_MS  Edge-to-cloud delay (default: 25)"
        echo "  EDGE_TO_EDGE_DELAY_MS   Edge-to-edge delay (default: 15)"
        echo "  JITTER_MS               Jitter ± (default: 5)"
        exit 1
        ;;
esac
