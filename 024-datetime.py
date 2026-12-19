"""Timezone-aware dates and durations."""
from datetime import datetime, timedelta, timezone

if __name__ == "__main__":
    now = datetime.now(timezone.utc)
    print(now.isoformat())
    print((now + timedelta(days=7)).isoformat())
