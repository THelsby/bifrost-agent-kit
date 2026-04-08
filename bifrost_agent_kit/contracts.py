"""Neutral runtime contracts shared by Odin- and Vili-owned agent services."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass(frozen=True)
class AgentCapability:
    """A capability exposed by a product-owned runtime worker."""

    key: str
    description: str
    allows_mutation: bool = False


@dataclass(frozen=True)
class RuntimeJob:
    """A product-defined work item translated into a generic runtime envelope."""

    product: str
    job_id: str
    job_type: str
    title: str
    priority: str
    payload: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class JobLease:
    """Claim metadata owned by the embedding product service."""

    lease_id: str
    worker_id: str
    acquired_at: datetime = field(default_factory=utc_now)
    expires_at: datetime | None = None


@dataclass(frozen=True)
class ExecutionRequest:
    """Concrete execution request handed to a product-owned runtime worker."""

    job: RuntimeJob
    lease: JobLease
    capabilities: tuple[AgentCapability, ...] = ()
    prompt: str = ""


@dataclass(frozen=True)
class ExecutionResult:
    """Terminal result emitted by a product-owned runtime worker."""

    job_id: str
    status: str
    summary: str = ""
    artifacts: tuple[str, ...] = ()
    metrics: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RuntimeEvent:
    """Structured runtime event stream record."""

    job_id: str
    event_type: str
    message: str
    created_at: datetime = field(default_factory=utc_now)
    payload: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class SessionRecord:
    """Persisted session snapshot for recovery and resume."""

    session_id: str
    product: str
    job_id: str
    status: str
    worker_id: str | None = None
    lease_id: str | None = None
    started_at: datetime = field(default_factory=utc_now)
    last_heartbeat_at: datetime | None = None
    state: dict[str, Any] = field(default_factory=dict)
