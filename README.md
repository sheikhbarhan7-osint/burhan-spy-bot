# Safe Telegram Bot Starter

यह एक छोटा, deploy-ready Telegram bot starter है। इसमें `/start`, `/help`, `/status`
और admin access check शामिल हैं। इसमें bulk SMS भेजने या किसी डिवाइस पर संदेशों की
बाढ़ लाने वाली functionality शामिल नहीं है।

## Setup

1. Python 3.10 या 3.11 इस्तेमाल करें।
2. Dependencies install करें:

   ```bash
   pip install -r requirements.txt
   ```

3. `.env.example` की कॉपी बनाकर `.env` नाम दें।
4. `.env` में नया Telegram bot token और admin Telegram user ID डालें।
5. Bot चलाएँ:

   ```bash
   python main.py
   ```

## Wispbyte

- Python runtime चुनें।
- `requirements.txt` को dependency file के रूप में रखें।
- Start command: `python main.py`
- `BOT_TOKEN` और `ADMIN_IDS` environment variables सेट करें।

**Security:** पुराने/shared किए गए bot tokens को @BotFather में revoke करें।
Token को source code या public repository में न रखें।
