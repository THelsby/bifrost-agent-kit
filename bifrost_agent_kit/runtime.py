"""Protocol layer for product-owned runtimes built on bifrost-agent-kit."""

from __future__ import annotations

from typing import Protocol

from .contracts import ExecutionRequest, ExecutionResult, RuntimeEvent, RuntimeJob, SessionRecord


class ProductJobAdapter(Protocol):
    """Translate product records into generic runtime jobs and back."""

    def build_runtime_job(self, source_id: str) -> RuntimeJob: ...

    def apply_result(self, result: ExecutionResult) -> None: ...


class SessionStore(Protocol):
    """Persistence boundary for product-owned runtime sessions."""

    def save_session(self, session: SessionRecord) -> None: ...

    def load_session(self, session_id: str) -> SessionRecord | None: ...

    def delete_session(self, session_id: str) -> None: ...


class AgentExecutor(Protocol):
    """Execution engine contract used by a product-owned runtime service."""

    def execute(self, request: ExecutionRequest) -> ExecutionResult: ...

    def emit(self, event: RuntimeEvent) -> None: ...


class RuntimeHooks(Protocol):
    """Product-owned lifecycle hooks around execution."""

    def before_execute(self, request: ExecutionRequest) -> None: ...

    def after_execute(self, result: ExecutionResult) -> None: ...

    def on_failure(self, job: RuntimeJob, exc: Exception) -> None: ...
