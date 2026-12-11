# Core-betz Telegram Bot — Render.com

This project replies to `/start` with your banner, welcome message, and two inline URL buttons.

## Included
- `app.py`: Flask Telegram webhook
- `public/banner.jpg`: banner image supplied in the chat
- `requirements.txt`: Python dependencies
- `render.yaml`: Render Blueprint configuration

## Step 1 — Create a Telegram bot
1. Open Telegram and chat with `@BotFather`.
2. Send `/newbot` and follow the prompts.
3. Copy the bot token privately.
4. If you previously posted an old token in a chat, revoke it with BotFather and use only the new token.

## Step 2 — Upload to GitHub
1. Download and extract this ZIP.
2. Create a new GitHub repository.
3. Upload all files and folders from this extracted project (not the ZIP file itself).
4. Make sure `app.py`, `requirements.txt`, `render.yaml`, and `public/banner.jpg` are in the repository root/paths shown.

## Step 3 — Deploy on Render
1. Sign in at https://render.com/ using GitHub.
2. Choose **New +** → **Blueprint** (or create a Web Service manually).
3. Select your GitHub repository and deploy.
4. If using the Blueprint, Render reads `render.yaml`. Enter your NEW bot token when prompted for `BOT_TOKEN`.
5. Wait for deployment to finish. Copy the service URL, e.g. `https://your-service-name.onrender.com`.

For a manual Web Service, use:
- Runtime: Python
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Environment Variables:
  - `BOT_TOKEN` = your NEW BotFather token
  - `JOIN_CHANNEL_URL` = `https://t.me/+8_Spi9qPZtZlNjU9`
  - `VIP_GROUP_URL` = `https://t.me/+8_Spi9qPZtZlNjU9`
  - `WEBHOOK_SECRET` = a long random string (optional, but recommended)

## Step 4 — Check the banner
Open `https://YOUR-RENDER-SERVICE.onrender.com/banner.jpg` in a browser.
You should see your uploaded banner. The bot automatically builds this image URL from Render's `RENDER_EXTERNAL_URL`; no `BANNER_URL` variable is needed.

## Step 5 — Set the Telegram webhook
Replace `NEW_BOT_TOKEN` and `YOUR-RENDER-SERVICE` below, then open the URL in a browser:

`https://api.telegram.org/botNEW_BOT_TOKEN/setWebhook?url=https://YOUR-RENDER-SERVICE.onrender.com/webhook`

If you configured `WEBHOOK_SECRET`, set it with a POST request instead (recommended). Easiest: leave `WEBHOOK_SECRET` blank for this first setup, set the webhook with the browser URL above, then test. For secret-token protection, use a tool that can send POST JSON to Telegram's setWebhook API with `secret_token` set to the same value.

Telegram should return JSON with `"ok": true`.

## Step 6 — Test
1. Open your bot in Telegram.
2. Press **Start** or send `/start`.
3. It should send one photo message with the banner, welcome caption, and two buttons.

## Free-plan note
Render's free web services may spin down after inactivity. The first request after sleeping can take a while to wake the service. Free plans have usage and availability limits and are not guaranteed to provide uninterrupted 24/7 operation. Check Render's current plan limits before deploying.

## Security
- Never put your bot token in source code or commit it to GitHub.
- Keep it only in Render Environment Variables.
- If a token has been exposed, revoke it in BotFather and replace the Render value.
- The two buttons currently use the same invite URL supplied by you. Change either environment variable if the destinations should differ.
- A button link does not verify whether a user joined a channel; membership verification requires extra bot logic.

## Legal/platform note
Check applicable laws and Telegram rules before promoting real-money gaming or gambling. Do not claim guaranteed winnings or guaranteed payouts.
