# free signals: https://194-242-56-10.sslip.io/m/gh
"""Risk management package — position sizing, circuit breakers, daily limits, capital allocation."""
from src.risk.capital_allocator import (
    CapitalAllocator,
    CapitalAllocatorConfig,
    CapitalAllocatorState,
)

__all__ = [
    "CapitalAllocator",
    "CapitalAllocatorConfig",
    "CapitalAllocatorState",
]
