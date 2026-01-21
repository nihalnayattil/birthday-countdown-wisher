# birthday-countdown-wisher

A small Python script that sends birthday countdown messages before midnight and birthday wishes exactly at 12:00 AM.

I made this for personal use to wish a friend automatically without staying awake and typing everything manually.

It uses simple keyboard automation, nothing fancy.

---

## What this script does

- Sends countdown messages from **11:00 PM to 12:00 AM**
  - Example: `15 minutes left 🎉`
- Sends **3 birthday messages at midnight**
- Uses normal birthday emojis (copied, not typed)
- Adds human-like delays so messages don’t look robotic
- Prints clear logs in the terminal so you know what’s happening

Works with:
- WhatsApp Web
- Instagram DMs
- Telegram
- Any app where typing and pasting works

---

## How it works (important to understand)

This script uses **UI automation**.

That means:
- You must open the chat yourself
- You must click inside the message input box
- The script types and pastes messages where your cursor is

It does NOT:
- open apps
- search for contacts
- run in the background

If the window loses focus, it will type in the wrong place.

---

## Requirements

- Python **3.8 or higher**
- Desktop system (Windows / Linux / macOS)
- Internet connection (for chat apps)

Python libraries used:
- `pyautogui`
- `pyperclip`

---

## Setup (with virtual environment)

Clone the repository:
```bash
git clone https://github.com/yourusername/birthday-countdown-wisher.git
cd birthday-countdown-wisher
````

Create a virtual environment:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

You should now see `(venv)` in your terminal.

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

1. Open WhatsApp Web / Instagram / Telegram
2. Open the chat you want to send messages to
3. Click inside the message input box
4. Run the script:

```bash
python countdown_wisher.py
```

The script waits **10 seconds** before starting so you can focus the chat.

Do not touch the mouse or keyboard while it’s running.

To stop immediately, move the mouse to the **top-left corner** of the screen.

---

## Example console output

```
[INFO] Script started
[INFO] Waiting 10 seconds for chat focus
[SENT] 30 minutes left 🎈
[SENT] 10 minutes left ❤️
[INFO] Midnight reached
[SENT] Birthday message 1/3
[SENT] Birthday message 2/3
[SENT] Birthday message 3/3
[INFO] Script finished successfully
```

---

## Limitations

* Depends on screen focus
* Will stop if the system sleeps
* Not suitable for servers or background execution
* Uses UI automation, not official APIs

This is meant for **personal use**, not production systems.

---

## Disclaimer

Use this script responsibly and respect the terms of the platforms you use it on.
I’m not responsible for misuse.