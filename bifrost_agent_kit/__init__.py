"""Shared source-level contracts for product-owned agent runtimes."""

from .contracts import (
    AgentCapability,
    ExecutionRequest,
    ExecutionResult,
    JobLease,
    RuntimeEvent,
    RuntimeJob,
    SessionRecord,
)
from .runtime import AgentExecutor, ProductJobAdapter, RuntimeHooks, SessionStore

__all__ = [
    "AgentCapability",
    "AgentExecutor",
    "ExecutionRequest",
    "ExecutionResult",
    "JobLease",
    "ProductJobAdapter",
    "RuntimeEvent",
    "RuntimeHooks",
    "RuntimeJob",
    "SessionRecord",
    "SessionStore",
]
