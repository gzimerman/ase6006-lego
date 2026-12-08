"""Connect to the SPIKE Prime from the computer running VS Code."""

import asyncio
from contextlib import asynccontextmanager
from pathlib import Path

from pybricksdev.ble import find_device
from pybricksdev.connections.pybricks import PybricksHubBLE


@asynccontextmanager
async def connect_robot(name: str = "Boss man"):
    """Yield the connected hub and disconnect when the caller is done."""
    device = await find_device(name)
    hub = PybricksHubBLE(device)
    await hub.connect()
    try:
        yield hub
    finally:
        await hub.disconnect()


async def main():
    print("Searching for Boss man...")
    async with connect_robot() as hub:
        await hub.run(Path(__file__).resolve().parent / "tests" / "hub-smoke.py")


if __name__ == "__main__":
    asyncio.run(main())
