from unittest.mock import MagicMock, patch
import pytest
from services.supabase_service import load_posted, save_posted, cleanup_old_links


@patch("services.supabase_service.supabase")
def test_load_posted_success(mock_supabase):
    mock_query = MagicMock()
    mock_supabase.table.return_value.select.return_value.gte.return_value.execute.return_value.data = [
        {"link": "https://example.com/1"},
        {"link": "https://example.com/2"},
    ]

    result = load_posted(3)
    assert result == {"https://example.com/1", "https://example.com/2"}


@patch("services.supabase_service.supabase")
def test_load_posted_empty_or_error(mock_supabase):
    mock_supabase.table.return_value.select.return_value.gte.return_value.execute.side_effect = Exception("DB error")

    result = load_posted(3)
    assert result == set()


@patch("services.supabase_service.supabase")
def test_save_posted_success(mock_supabase):
    mock_supabase.table.return_value.insert.return_value.execute.return_value.data = [{"id": 1}]

    result = save_posted("https://example.com/1", "TestFeed", "Test Title")
    assert result is True


@patch("services.supabase_service.supabase")
def test_save_posted_duplicate_key(mock_supabase):
    mock_supabase.table.return_value.insert.return_value.execute.side_effect = Exception("duplicate key value violates unique constraint")

    result = save_posted("https://example.com/1", "TestFeed", "Test Title")
    assert result is True


@patch("services.supabase_service.supabase")
def test_save_posted_error(mock_supabase):
    mock_supabase.table.return_value.insert.return_value.execute.side_effect = Exception("Connection lost")

    result = save_posted("https://example.com/1", "TestFeed", "Test Title")
    assert result is False


@patch("services.supabase_service.supabase")
def test_cleanup_old_links(mock_supabase):
    cleanup_old_links(3)
    mock_supabase.table.assert_called_with("posted_links")
