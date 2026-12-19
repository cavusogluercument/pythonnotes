"""HTTP JSON client. Network access is opt-in."""
import argparse
import json
from urllib.request import urlopen


def fetch_example() -> dict:
    with urlopen("https://jsonplaceholder.typicode.com/todos/1", timeout=10) as response:
        return json.load(response)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    print(fetch_example() if args.live else {"id": 1, "title": "Offline example"})
