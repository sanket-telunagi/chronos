import asyncio
from engine.runner import ChronosEngine
from ui.dashboard import Dashboard


async def main():
    engine = ChronosEngine()
    ui = Dashboard()
    flow = ["User Profile Loader", "Inventory Scanner", "Analytics Engine"]
    await engine.run_flow(flow)
    ui.render(engine.results)


if __name__ == "__main__":
    asyncio.run(main())
