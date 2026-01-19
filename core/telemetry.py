import time
import psutil
import os
import gc
from contextlib import contextmanager


class TelemetryTracker:
    def __init__(self):
        self.proc = psutil.Process(os.getpid())

    @contextmanager
    def track(self):
        gc.collect()
        start_mem = self.proc.memory_info().rss / (1024**2)
        start_time_ns = time.perf_counter_ns()

        class Metrics:
            duration_ns = 0
            mem_delta = 0.0

        metrics = Metrics()
        yield metrics

        metrics.duration_ns = time.perf_counter_ns() - start_time_ns
        gc.collect()
        end_mem = self.proc.memory_info().rss / (1024**2)
        metrics.mem_delta = max(0, end_mem - start_mem)
