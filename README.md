# Telegram Media Uploader Bot

A Telegram bot that accepts images, videos, and files as input and uploads them to Google Drive.

## Requirements

- Python 3.10+
- python-telegram-bot
- google-api-python-client
- google-auth-oauthlib
- google-auth-httplib2

## Installation

1. Clone or download the project.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Setup

1. Create a new bot via [BotFather](https://t.me/botfather) on Telegram.
2. Get your bot token from BotFather.
3. Set up Google Drive API:
   - Go to [Google Cloud Console](https://console.cloud.google.com/).
   - Create a new project or select an existing one.
   - Enable the Google Drive API.
   - Create credentials (OAuth 2.0 Client ID) and download the `credentials.json` file.
   - Place `credentials.json` in the project root directory.
4. Replace `'YOUR_BOT_TOKEN'` in `app.py` with your actual bot token.

## Running the Bot

```
python app.py
```

The bot will start polling for messages.

## Usage

1. Start a chat with your bot on Telegram.
2. Send the `/start` command to get a welcome message.
3. Send images, videos, or any files to the bot.
4. The bot will upload the files to your Google Drive and reply with the file link.

## Features

- Accepts photos, videos, and documents.
- Uploads files to Google Drive.
- Provides shareable links to uploaded files.
- Automatically deletes local files after uploading.
- Supports concurrent uploads with unique filenames.
- Basic logging.
- Error handling for upload failures.

## Test Plan

### Test 1: Upload Photo
- Action: Send a photo to the bot.
- Expected: Bot uploads to Drive and replies with a link.

### Test 2: Upload Video
- Action: Send a video to the bot.
- Expected: Bot uploads to Drive and replies with a link.

### Test 3: Upload Document
- Action: Send a document/file to the bot.
- Expected: Bot uploads to Drive and replies with a link.

### Test 4: Upload Failure
- Action: Send a file when credentials are invalid.
- Expected: Bot replies with an error message.
