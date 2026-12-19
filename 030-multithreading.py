"""Thread pool for concurrent tasks."""
from concurrent.futures import ThreadPoolExecutor
from time import sleep


def simulated_io(value: int) -> int:
    sleep(0.01)
    return value * 2


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(simulated_io, range(5))))
