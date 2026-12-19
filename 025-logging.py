"""Logging / Günlük kaydı."""
import logging

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    logging.info("Application started")
    logging.warning("Example warning")
