import pyautogui
import pyperclip
import time
import random
from datetime import datetime

pyautogui.FAILSAFE = True

emojis = [
    "🎉", "🎂", "🥳", "🎈", "✨",
    "❤️", "💖", "💕",
    "😊", "😄", "😁",
    "🌸", "🌟"
]

long_messages = [
    "Happy Birthday ❤️ I’m really lucky to have you in my life 😊 Thank you for always being there for me, listening to me, and understanding me even when I don’t say much. I hope this year brings you happiness 🎉 good health, and peace ✨",
    "You are not just my best friend 💖 you are like family to me. Life is better with you around 😊 and I’m thankful for every memory we have made together 🎈 I wish you success, smiles, and everything you truly deserve 🎂",
    "On your birthday 🎉 I just want you to know how important you are to me ❤️ No matter what happens, I’ll always be there for you 😊 Stay the same kind, strong, and beautiful person you are 💕 Enjoy your day 🥳❤️"
]

def paste_text(text):
    pyperclip.copy(text)
    pyautogui.hotkey("ctrl", "v")
    pyautogui.press("enter")

def human_delay(text):
    time.sleep(len(text) * random.uniform(0.03, 0.05))

print("[INFO] Script started")
print("[INFO] Waiting 10 seconds for chat focus")
time.sleep(10)

sent_minutes = set()

while True:
    now = datetime.now()

    if now.hour == 0 and now.minute == 0:
        print("[INFO] Midnight reached")
        for i, msg in enumerate(long_messages, start=1):
            paste_text(msg)
            print(f"[SENT] Birthday message {i}/3")
            human_delay(msg)
        print("[INFO] Script finished successfully")
        break

    if now.hour == 23:
        if now.minute not in sent_minutes:
            minutes_left = 60 - now.minute
            emoji = random.choice(emojis)

            pyautogui.typewrite(
                f"{minutes_left} minutes left ",
                interval=random.uniform(0.04, 0.07)
            )
            pyperclip.copy(emoji)
            pyautogui.hotkey("ctrl", "v")
            pyautogui.press("enter")

            print(f"[SENT] {minutes_left} minutes left {emoji}")
            sent_minutes.add(now.minute)

        time.sleep(1)
    else:
        time.sleep(5)
