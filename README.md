# News Channel Backend

## Description

This project is an automated backend for a news channel that aggregates RSS feeds from multiple Brazilian news sources. It processes the latest news, prevents duplicates, and automatically publishes new entries to a Telegram channel. It uses Supabase as a database to keep track of already published links.

## Features

- **RSS Feed Aggregation**: Collects news from multiple configured RSS sources.
- **Telegram Publishing**: Sends formatted messages to a Telegram channel.
- **Duplicate Prevention**: Checks and stores published links to prevent republication.
- **Automatic Cleanup**: Removes old links (older than 3 days) to keep the database lightweight.
- **Resilient Processing**: Handles parsing errors and connection retries gracefully.

## Prerequisites

- Python 3.8 or higher
- A [Supabase](https://supabase.com/) account for the database
- A Telegram Bot (get the token via [@BotFather](https://t.me/botfather))

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd news_channel_backend
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On Linux/macOS:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### 1. Environment Variables (.env)

Create a `.env` file in the root directory of the project with the following variables:

```env
TELEGRAM_CHANNEL=your_channel_name_or_id
TELEGRAM_TOKEN=your_telegram_bot_token
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
```

- `TELEGRAM_CHANNEL`: Your channel username (for public channels) or channel ID.
- `TELEGRAM_TOKEN`: Your Telegram bot token.
- `SUPABASE_URL`: Your Supabase project URL (found under Settings > API).
- `SUPABASE_KEY`: Your Supabase anon/public API key (found under Settings > API).

### 2. Supabase Database

Run the SQL script `db/init_db.sql` in your Supabase project to create the required table:

- Go to your Supabase dashboard > SQL Editor
- Paste and execute the contents of `db/init_db.sql`

### 3. RSS Feeds

The file `data/feeds.json` contains the list of feeds to be monitored. You can edit this file to add or remove sources:

```json
{
  "feeds": [
    {
      "name": "Source Name",
      "url": "https://example.com/feed/"
    }
  ]
}
```

## Usage

After configuration, run the main script:

```bash
python main.py
```

The bot will:
- Load already published links from Supabase
- Clean up old links
- Process each RSS feed
- Publish new items to the Telegram channel
- Save the newly published links to the database

### Scheduled Execution

To run the bot continuously or periodically (e.g., every hour), use a task scheduler such as `cron` on Linux or Task Scheduler on Windows.

Example cron configuration (Linux/macOS):
```bash
0 * * * * /path/to/venv/bin/python /path/to/main.py
```

## Project Structure

- `main.py`: Main entry point script
- `config.py`: Environment variable loading and configuration constants
- `logger.py`: Logger configuration
- `data/feeds.json`: RSS feeds configuration
- `db/init_db.sql`: Database schema definition
- `rss/feed_processor.py`: RSS feed parsing and processing logic
- `services/`: Telegram and Supabase service integrations
- `utils/`: Helpers for text and date/time manipulation
- `tests/`: Automated test suite with pytest
- `requirements.txt`: Python dependencies
- `README.md`: Project documentation

## Dependencies

- `feedparser`: Parses RSS feeds
- `requests`: Handles Telegram API requests
- `beautifulsoup4`: Strips and cleans HTML from summaries
- `python-dotenv`: Loads environment variables from `.env`
- `supabase`: Official Python client for Supabase

## Logging

The project uses Python's standard `logging` module to track activities, including:
- Supabase connection status
- Feed processing events
- Telegram message dispatching
- Errors and warnings

## Error Handling

- Automatic retries on Telegram send failures
- Resilient parsing for malformed feeds
- Continued execution across feeds even if an individual feed fails
