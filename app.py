import os
import logging
import threading
import time
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from instagram_downloader import download_instagram_reel

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DOWNLOAD_DIR = 'downloads'

def ensure_download_dir():
    """Ensure the downloads directory exists."""
    if not os.path.exists(DOWNLOAD_DIR):
        os.makedirs(DOWNLOAD_DIR)

def delete_file_after_send(filepath):
    """Delete the file after sending."""
    def delete():
        try:
            os.remove(filepath)
            logger.info(f"Deleted file {filepath}")
        except Exception as e:
            logger.error(f"Failed to delete {filepath}: {e}")
    thread = threading.Thread(target=delete)
    thread.start()

def cleanup_old_files():
    """Clean up files older than 1 hour."""
    def cleanup():
        while True:
            try:
                ensure_download_dir()
                current_time = time.time()
                for filename in os.listdir(DOWNLOAD_DIR):
                    filepath = os.path.join(DOWNLOAD_DIR, filename)
                    if os.path.isfile(filepath):
                        file_age = current_time - os.path.getmtime(filepath)
                        if file_age > 3600:  # 1 hour = 3600 seconds
                            os.remove(filepath)
                            logger.info(f"Cleaned up old file: {filepath}")
            except Exception as e:
                logger.error(f"Error during cleanup: {e}")
            time.sleep(300)  # Check every 5 minutes

    thread = threading.Thread(target=cleanup, daemon=True)
    thread.start()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /start command."""
    await update.message.reply_text(
        "Welcome to the Instagram Reels Downloader Bot!\n\n"
        "Send me an Instagram Reel URL and I'll download the video and save it locally.\n"
        "Use /videos to get all downloaded MP4 files."
    )

async def handle_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming text messages with Instagram URLs."""
    message = update.message
    url = message.text.strip()

    if not url.startswith('https://www.instagram.com/reel/'):
        await update.message.reply_text("Please send a valid Instagram Reel URL (e.g., https://www.instagram.com/reel/ABC123/).")
        return

    await update.message.reply_text("Downloading the Reel... Please wait.")
    try:
        filepath = download_instagram_reel(url)
        logger.info(f"Downloaded reel to {filepath}")

        if os.path.exists(filepath):
            file_size = os.path.getsize(filepath)
            if file_size > 1000:  # Real videos are larger than 1KB
                await update.message.reply_text("Download successful! The video has been saved locally.")
            else:
                await update.message.reply_text("Sorry, unable to download this Reel. Instagram's restrictions make it difficult to download videos without authentication. Please try a different Reel or consider using Instagram's official sharing features.")
        else:
            await update.message.reply_text("Failed to save the downloaded video.")
    except Exception as e:
        logger.error(f"Process failed: {e}")
        await update.message.reply_text(f"Failed to process the Reel: {str(e)}")

async def videos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /videos command to send all MP4 files from downloads directory."""
    ensure_download_dir()
    mp4_files = [f for f in os.listdir(DOWNLOAD_DIR) if f.endswith('.mp4')]

    if not mp4_files:
        await update.message.reply_text("No MP4 files found in the downloads directory.")
        return

    await update.message.reply_text(f"Found {len(mp4_files)} MP4 file(s). Sending them now...")

    for filename in mp4_files:
        filepath = os.path.join(DOWNLOAD_DIR, filename)
        try:
            with open(filepath, 'rb') as video_file:
                await update.message.reply_document(video_file, filename=filename, caption=filename)
        except Exception as e:
            logger.error(f"Failed to send {filename}: {e}")
            await update.message.reply_text(f"Failed to send {filename}.")

if __name__ == '__main__':
    # Start cleanup thread
    cleanup_old_files()

    # Replace 'YOUR_BOT_TOKEN' with your actual bot token from BotFather
    TOKEN = '8227138394:AAG-FAref0YY7QnLciykuVKGGE6SyeEvPFA'
    application = ApplicationBuilder().token(TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("videos", videos))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_url))

    # Start the bot
    application.run_polling()
