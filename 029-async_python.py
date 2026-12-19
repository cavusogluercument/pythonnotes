"""Cooperative concurrency with asyncio."""
import asyncio


async def task(name: str) -> str:
    await asyncio.sleep(0.01)
    return name


async def main() -> None:
    print(await asyncio.gather(task("A"), task("B")))


if __name__ == "__main__":
    asyncio.run(main())
