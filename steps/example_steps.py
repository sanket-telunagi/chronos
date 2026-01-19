import asyncio
import time
from engine.registry import StepRegistry


@StepRegistry.register(name="User Profile Loader")
def load_user():
    # Returning a complex dictionary
    time.sleep(0.3)
    return {
        "id": 1024,
        "metadata": {
            "role": "admin",
            "permissions": ["read", "write", "execute"],
            "last_login": "2023-10-27T10:00:00Z",
        },
        "active": True,
    }


@StepRegistry.register(name="Inventory Scanner")
async def scan_items():
    await asyncio.sleep(0.8)
    return [
        {"sku": "APPLE-01", "qty": 50, "warehouse": "North"},
        {"sku": "BANANA-02", "qty": 120, "warehouse": "South"},
    ]


@StepRegistry.register(name="Analytics Engine")
def run_analytics():
    # Simulate high memory and complex return
    _ = [i for i in range(1_500_000)]
    return {
        "metrics": {"throughput": 850.4, "error_rate": 0.002, "latency_p95": 14.2},
        "tags": ["production", "v2.1", "optimized"],
    }
