import time
from collections import defaultdict, deque
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from telegram.constants import ChatPermissions
import datetime

TOKEN = "9290748785:AAG3MCpDZY4sx9lOYMBGO6KhFoQ0MNKOCSg"

BAD_WORDS = ["كس", "خول", "متناك", "شرموطة", "كلب", "حمار", "زبالة", "fuck", "shit", "bitch"]

warnings = defaultdict(int)
user_messages = defaultdict(deque)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("البوت شغال ✅ بحمي الجروب")

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return
    user_id = update.message.from_user.id
    chat_id = update.message.chat_id
    text = update.message.text.lower()

    # حماية من السبام - 5 رسايل في 10 ثواني
    now = time.time()
    user_messages[user_id].append(now)
    while user_messages[user_id] and now - user_messages[user_id][0] > 10:
        user_messages[user_id].popleft()
    if len(user_messages[user_id]) > 5:
        try:
            await update.message.delete()
            await context.bot.restrict_chat_member(chat_id, user_id, ChatPermissions(can_send_messages=False), until_date=datetime.datetime.now() +
