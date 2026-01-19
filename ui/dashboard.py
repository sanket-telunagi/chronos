import json
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.pretty import Pretty
from rich.syntax import Syntax
from rich.text import Text
from rich import box
from typing import List, Any
from core.models import StepResult


class Dashboard:
    P_LAVENDER = "#D1C4E9"
    P_MINT = "#C8E6C9"
    P_SKY = "#BBDEFB"
    P_PEACH = "#FFCCBC"
    P_CREAM = "#FFF9C4"

    def __init__(self):
        self.console = Console()

    @staticmethod
    def format_duration(ns: int) -> str:
        if ns == 0:
            return "0 ns"
        if ns < 1000:
            return f"{ns} ns"
        elif ns < 1_000_000:
            return f"{ns / 1000:.3f} \u03bcs"
        elif ns < 1_000_000_000:
            return f"{ns / 1_000_000:.3f} ms"
        else:
            sec = ns / 1e9
            return f"{sec:.4f} s" if sec < 60 else f"{int(sec // 60)}m {sec % 60:.2f}s"

    @staticmethod
    def format_memory(mb: float) -> str:
        b = mb * 1024 * 1024
        for unit in ["B", "KB", "MB", "GB"]:
            if abs(b) < 1024:
                return f"{b:.2f} {unit}"
            b /= 1024
        return f"{b:.2f} TB"

    def _get_italic_content(self, data: Any):
        """Wraps output in an italicized container."""
        renderable = None
        if isinstance(data, (dict, list)):
            renderable = Pretty(data, expand_all=True)
        elif isinstance(data, str):
            try:
                parsed = json.loads(data)
                renderable = Syntax(
                    json.dumps(parsed, indent=4),
                    "json",
                    theme="monokai",
                    background_color="default",
                )
            except Exception as e:
                print(e)
                renderable = Text(data, style="italic")
        else:
            renderable = Text(str(data), style="italic")

        # Trick: Wrap in a borderless table to force the 'italic' style on sub-renderables
        wrapper = Table.grid()
        wrapper.add_row(renderable)
        wrapper.style = "italic"
        return wrapper

    def render(self, results: List[StepResult]):
        self.console.print("\n" * 2)

        # Table
        table = Table(
            title=f"[bold {self.P_LAVENDER}]STAGE PERFORMANCE METRICS[/]",
            box=box.HORIZONTALS,
            border_style="grey30",
        )
        table.add_column("Step Name", style=self.P_SKY, width=30)
        table.add_column("Status", justify="center")
        table.add_column("Precise Duration", justify="right", style=self.P_MINT)
        table.add_column("Memory Delta", justify="right", style=self.P_PEACH)

        for r in results:
            table.add_row(
                r.name,
                f"[{self.P_MINT}]{r.status}[/]",
                self.format_duration(r.duration_ns),
                self.format_memory(r.mem_delta),
            )

        self.console.print(table, "\n" * 2)

        # Inspection (Italicized)
        self.console.print(
            f"[bold {self.P_LAVENDER}]INSPECT DATA OUTPUTS (ITALIC)[/]\n"
        )
        for r in results:
            self.console.print(
                Panel(
                    self._get_italic_content(r.return_value),
                    title=f"[{self.P_SKY}]Step: {r.name}[/]",
                    border_style="grey23",
                    padding=(1, 4),
                    subtitle=f"[grey50]Exec Time: {self.format_duration(r.duration_ns)}[/]",
                )
            )
            self.console.print("")

        # Summary
        total_ns = sum(r.duration_ns for r in results)
        grid = Table.grid(expand=True)
        grid.add_row(f"[{self.P_SKY}]Total Stages[/]", f"{len(results)}")
        grid.add_row(
            f"[{self.P_MINT}]Active Execution Time[/]",
            f"[bold]{self.format_duration(total_ns)}[/]",
        )
        self.console.print(
            Panel(
                grid,
                title=f"[bold {self.P_CREAM}]PIPELINE COMPLETE[/]",
                border_style=self.P_LAVENDER,
                width=60,
                padding=(1, 2),
            )
        )
        self.console.print("\n" * 2)
