from unittest.mock import MagicMock, patch
from types import SimpleNamespace
from rss.feed_processor import process_feed


def test_process_feed_missing_url():
    session = MagicMock()
    feed_info = {"name": "Test Feed"}
    posted_links = set()

    process_feed(session, feed_info, posted_links)
    assert len(posted_links) == 0


@patch("rss.feed_processor.feedparser.parse")
def test_process_feed_empty_entries(mock_parse):
    mock_parse.return_value = SimpleNamespace(entries=[])
    session = MagicMock()
    feed_info = {"name": "Test Feed", "url": "https://example.com/rss"}
    posted_links = set()

    process_feed(session, feed_info, posted_links)
    assert len(posted_links) == 0


@patch("rss.feed_processor.time.sleep", return_value=None)
@patch("rss.feed_processor.save_posted", return_value=True)
@patch("rss.feed_processor.send_message", return_value=True)
@patch("rss.feed_processor.is_recent", return_value=True)
@patch("rss.feed_processor.feedparser.parse")
def test_process_feed_success(mock_parse, mock_is_recent, mock_send, mock_save, mock_sleep):
    mock_parse.return_value = SimpleNamespace(
        entries=[
            {
                "link": "https://example.com/article1?ref=rss&tag=tech",
                "title": "Test Title & News",
                "summary": "<p>Article summary</p>",
            }
        ]
    )

    session = MagicMock()
    feed_info = {"name": "Tech News", "url": "https://example.com/rss"}
    posted_links = set()

    process_feed(session, feed_info, posted_links)

    assert "https://example.com/article1?ref=rss&tag=tech" in posted_links
    assert mock_send.call_count == 1
    # Check that the link and title in the sent message are properly escaped
    sent_message = mock_send.call_args[0][2]
    assert "https://example.com/article1?ref=rss&amp;tag=tech" in sent_message
    assert "Test Title &amp; News" in sent_message
    assert mock_save.call_count == 1


@patch("rss.feed_processor.feedparser.parse")
def test_process_feed_skips_already_posted(mock_parse):
    mock_parse.return_value = SimpleNamespace(
        entries=[
            {
                "link": "https://example.com/already_posted",
                "title": "Old Article",
                "summary": "Summary",
            }
        ]
    )

    session = MagicMock()
    feed_info = {"name": "Tech News", "url": "https://example.com/rss"}
    posted_links = {"https://example.com/already_posted"}

    with patch("rss.feed_processor.send_message") as mock_send:
        process_feed(session, feed_info, posted_links)
        mock_send.assert_not_called()
