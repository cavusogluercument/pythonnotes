"""File handling / Dosya işlemleri."""
from pathlib import Path
from tempfile import TemporaryDirectory


def main() -> None:
    # Temporary directory prevents overwriting existing files.
    with TemporaryDirectory() as directory:
        path = Path(directory) / "notes.txt"
        path.write_text("Python Notes\n", encoding="utf-8")
        print(path.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
