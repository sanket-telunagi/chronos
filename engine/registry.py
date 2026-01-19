import importlib
import pkgutil
from typing import Callable, Dict
import steps


class StepRegistry:
    _registry: Dict[str, Callable] = {}

    @classmethod
    def register(cls, name: str = None):
        def decorator(func: Callable):
            step_name = name or func.__name__
            cls._registry[step_name] = func
            return func

        return decorator

    @classmethod
    def discover(cls):
        for loader, module_name, is_pkg in pkgutil.walk_packages(
            steps.__path__, steps.__name__ + "."
        ):
            importlib.import_module(module_name)
