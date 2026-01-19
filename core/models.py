from dataclasses import dataclass
from typing import Any, Optional
from enum import Enum, auto


class ExecutionMode(Enum):
    SEQUENTIAL = auto()
    PARALLEL = auto()


@dataclass
class StepResult:
    name: str
    status: str
    duration: float
    mem_delta: float
    return_value: Any = None
    error: Optional[str] = None
    duration_ns: int = 0  # High precision storage
