from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import pytest
from utils.date import is_recent


def test_is_recent_with_recent_entry():
    now_utc = datetime.now(timezone.utc)
    entry_time = (now_utc - timedelta(hours=2)).timetuple()[:6]
    entry = SimpleNamespace(published_parsed=entry_time)

    assert is_recent(entry, max_days=1) is True


def test_is_recent_with_old_entry():
    now_utc = datetime.now(timezone.utc)
    entry_time = (now_utc - timedelta(days=3)).timetuple()[:6]
    entry = SimpleNamespace(published_parsed=entry_time)

    assert is_recent(entry, max_days=1) is False


def test_is_recent_missing_published_parsed():
    entry = SimpleNamespace()
    assert is_recent(entry, max_days=1) is True


def test_is_recent_handles_exception():
    entry = SimpleNamespace(published_parsed="invalid_tuple_type")
    assert is_recent(entry, max_days=1) is True
