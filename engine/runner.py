import asyncio
import inspect
from core.models import StepResult, ExecutionMode
from core.telemetry import TelemetryTracker
from .registry import StepRegistry


class ChronosEngine:
    def __init__(self):
        self.tracker = TelemetryTracker()
        self.results = []

    async def _execute_single(self, name: str) -> StepResult:
        func = StepRegistry._registry.get(name)
        if not func:
            return StepResult(name, "NOT_FOUND", 0, 0, error="Step not registered")

        with self.tracker.track() as m:
            status, error, output = "SUCCESS", None, None
            try:
                if inspect.iscoroutinefunction(func):
                    output = await func()
                else:
                    output = await asyncio.to_thread(func)
            except Exception as e:
                status, error = "FAILED", str(e)

            res = StepResult(
                name=name,
                status=status,
                duration=m.duration_ns / 1e9,
                mem_delta=m.mem_delta,
                return_value=output,
                error=error,
                duration_ns=m.duration_ns,
            )
            return res

    async def run_flow(
        self, flow: list[str], mode: ExecutionMode = ExecutionMode.SEQUENTIAL
    ):
        StepRegistry.discover()
        if mode == ExecutionMode.SEQUENTIAL:
            for step_name in flow:
                self.results.append(await self._execute_single(step_name))
        else:
            async with asyncio.TaskGroup() as tg:
                tasks = [tg.create_task(self._execute_single(name)) for name in flow]
            self.results = [t.result() for t in tasks]
