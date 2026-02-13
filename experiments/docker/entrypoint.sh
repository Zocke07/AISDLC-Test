#!/bin/bash
# Entrypoint: apply tc netem for simulated edge latency, then exec CMD
set -e

# Apply network latency simulation if configured
if [ -n "$TC_DELAY_MS" ]; then
    # Find the default network interface
    IFACE=$(ip route | grep default | awk '{print $5}' | head -1)
    if [ -n "$IFACE" ]; then
        echo "[entrypoint] Applying tc netem: ${TC_DELAY_MS}ms delay, ${TC_JITTER_MS:-0}ms jitter on $IFACE"
        tc qdisc add dev "$IFACE" root netem \
            delay "${TC_DELAY_MS}ms" "${TC_JITTER_MS:-0}ms" distribution normal \
            2>/dev/null || echo "[entrypoint] tc netem already configured or not available"
    fi
fi

echo "[entrypoint] Starting: $@"
exec "$@"
