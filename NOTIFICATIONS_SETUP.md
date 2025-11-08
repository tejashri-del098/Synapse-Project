# Email Notifications Setup Guide

This guide will help you set up automatic email notifications for your Synapse knowledge management system.

## What You'll Get

- **Automated Weekly Reminders**: Receive emails when items are exactly 7 days old
- **Daily Checks**: System automatically checks every day at 9:00 AM
- **Beautiful Emails**: HTML-formatted emails with your knowledge items
- **Easy Testing**: Test endpoints to verify everything works

---

## Quick Setup (5 minutes)

### Step 1: Install Required Package

The notification system requires `APScheduler`. Install it:

```bash
cd backend
pip install APScheduler
```

Or install all requirements:

```bash
pip install -r requirements.txt
```

### Step 2: Configure Email Settings

1. **Copy the environment template:**
   ```bash
   cd backend
   cp .env.example .env
   ```

2. **Edit `.env` file** with your email settings:

   ```env
   # Enable notifications
   EMAIL_NOTIFICATIONS_ENABLED=true

   # For Gmail (recommended for beginners)
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587
   SENDER_EMAIL=your-email@gmail.com
   SENDER_PASSWORD=your-app-password-here
   RECIPIENT_EMAIL=your-email@gmail.com
   SENDER_NAME=Synapse Notifications
   ```

### Step 3: Get Gmail App Password

If using Gmail (easiest option):

1. Go to your Google Account: https://myaccount.google.com/
2. Enable **2-Step Verification** (if not already enabled)
3. Go to **App Passwords**: https://myaccount.google.com/apppasswords
4. Create a new app password:
   - App: Select "Other (Custom name)"
   - Name: "Synapse"
   - Click **Generate**
5. Copy the 16-character password (e.g., `abcd efgh ijkl mnop`)
6. Paste it in your `.env` file as `SENDER_PASSWORD` (remove spaces)

### Step 4: Restart Backend

Restart your backend server to load the new configuration:

```bash
cd backend
python main.py
```

You should see in the logs:
```
INFO:     Notification scheduler initialized and started
```

### Step 5: Test Your Setup

**Check notification status:**
```bash
curl http://localhost:8000/notifications/status
```

Expected response:
```json
{
  "enabled": true,
  "configured": true,
  "smtp_server": "smtp.gmail.com",
  "sender_email": "your-email@gmail.com",
  "recipient_email": "your-email@gmail.com",
  "scheduler_running": true
}
```

**Send a test email:**
```bash
curl -X POST http://localhost:8000/notifications/test
```

Expected response:
```json
{
  "success": true,
  "message": "Test email sent to your-email@gmail.com"
}
```

Check your inbox - you should receive a test email!

---

## Alternative Email Providers

### Outlook / Office 365

```env
EMAIL_NOTIFICATIONS_ENABLED=true
SMTP_SERVER=smtp.office365.com
SMTP_PORT=587
SENDER_EMAIL=your-email@outlook.com
SENDER_PASSWORD=your-password
RECIPIENT_EMAIL=your-email@outlook.com
```

### Yahoo Mail

```env
EMAIL_NOTIFICATIONS_ENABLED=true
SMTP_SERVER=smtp.mail.yahoo.com
SMTP_PORT=587
SENDER_EMAIL=your-email@yahoo.com
SENDER_PASSWORD=your-app-password
RECIPIENT_EMAIL=your-email@yahoo.com
```

### Custom SMTP Server

```env
EMAIL_NOTIFICATIONS_ENABLED=true
SMTP_SERVER=mail.yourdomain.com
SMTP_PORT=587  # or 465 for SSL
SENDER_EMAIL=noreply@yourdomain.com
SENDER_PASSWORD=your-password
RECIPIENT_EMAIL=user@yourdomain.com
```

---

## How It Works

1. **Background Scheduler**: Starts when the backend starts
2. **Daily Check**: Runs every day at 9:00 AM (configurable)
3. **Find 7-Day Items**: Checks for items created exactly 7 days ago
4. **Send Email**: If items found, sends a beautifully formatted email
5. **HTML Template**: Includes item title, summary, category, and type

### What the Email Looks Like

```
┌─────────────────────────────────────────┐
│         🎨 Synapse                      │
│    Your Weekly Knowledge Reminder       │
├─────────────────────────────────────────┤
│                                         │
│  📅 Items from a Week Ago               │
│                                         │
│  ┌───────────────────────────────────┐ │
│  │ Introduction to FastAPI            │ │
│  │ Type: Article | Category: Tech     │ │
│  │ Summary: A modern Python framework...│ │
│  │ Created: November 1, 2025          │ │
│  └───────────────────────────────────┘ │
│                                         │
│  [More items...]                        │
│                                         │
└─────────────────────────────────────────┘
```

---

## Customizing the Schedule

Want to change when notifications are sent? Edit `backend/scheduler.py`:

### Send at Different Time

```python
# Line ~50 in scheduler.py
self.scheduler.add_job(
    func=self.check_and_notify,
    trigger=CronTrigger(hour=18, minute=30),  # 6:30 PM daily
    id='daily_notification_check'
)
```

### Send Twice a Day

```python
# Morning notification
self.scheduler.add_job(
    func=self.check_and_notify,
    trigger=CronTrigger(hour=9, minute=0),
    id='morning_check'
)

# Evening notification
self.scheduler.add_job(
    func=self.check_and_notify,
    trigger=CronTrigger(hour=18, minute=0),
    id='evening_check'
)
```

### Send Weekly on Monday

```python
self.scheduler.add_job(
    func=self.check_and_notify,
    trigger=CronTrigger(day_of_week='mon', hour=9, minute=0),
    id='weekly_monday_check'
)
```

### For Testing: Every Hour

```python
self.scheduler.add_job(
    func=self.check_and_notify,
    trigger=CronTrigger(minute=0),  # Every hour on the hour
    id='hourly_check'
)
```

---

## Troubleshooting

### Problem: "Email service not configured"

**Solution:** Make sure all required variables are set in `.env`:
```env
EMAIL_NOTIFICATIONS_ENABLED=true
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your-email@gmail.com
SENDER_PASSWORD=your-app-password
```

### Problem: "Failed to connect to SMTP server"

**Solutions:**
- ✓ Check your email and password are correct
- ✓ For Gmail, use an **App Password**, not your regular password
- ✓ Check if SMTP port is correct (587 for TLS, 465 for SSL)
- ✓ Check your firewall isn't blocking outgoing SMTP

### Problem: Test email not received

**Solutions:**
- ✓ Check spam/junk folder
- ✓ Verify `RECIPIENT_EMAIL` is correct
- ✓ Check backend logs for errors
- ✓ Try sending to a different email address
- ✓ Add sender email to your contacts

### Problem: Emails going to spam

**Solutions:**
- ✓ Add sender email to your contacts
- ✓ Mark the email as "Not Spam"
- ✓ Use a verified email address
- ✓ For custom domains, configure SPF/DKIM records

### Problem: "Scheduler not running"

**Solutions:**
- ✓ Restart the backend server
- ✓ Check logs for scheduler initialization errors
- ✓ Verify APScheduler is installed: `pip list | grep APScheduler`

---

## Testing Notifications

### 1. Create a Test Item (7 days old)

You can manually test by creating an item and changing its timestamp:

```python
# In Python console or test script
from datetime import datetime, timedelta
import requests

# Create an item
item_data = {
    "title": "Test Weekly Reminder",
    "content": "This is a test item for notification testing",
    "category": "Testing",
    "type": "Article"
}

response = requests.post("http://localhost:8000/add_item", data=item_data)
print(response.json())
```

Then manually trigger a notification check:

```bash
curl -X POST http://localhost:8000/notifications/check
```

### 2. Check Backend Logs

Monitor the backend console for scheduler activity:

```
INFO:     Notification scheduler initialized and started
INFO:     Running scheduled check for 7-day-old items...
INFO:     Found 1 item(s) from 7 days ago
INFO:     Weekly reminder email sent successfully
```

### 3. Use Test Endpoint

The `/notifications/test` endpoint sends a test email immediately:

```bash
curl -X POST http://localhost:8000/notifications/test
```

This bypasses the 7-day check and sends a sample email right away.

---

## Disabling Notifications

To temporarily disable notifications:

1. **Option 1**: Set in `.env`:
   ```env
   EMAIL_NOTIFICATIONS_ENABLED=false
   ```

2. **Option 2**: Comment out scheduler in `main.py`:
   ```python
   # notification_scheduler.start()
   ```

3. Restart the backend

---

## Security Best Practices

1. **Never commit `.env` file**: Already in `.gitignore`
2. **Use App Passwords**: Don't use your main email password
3. **Rotate passwords regularly**: Change app passwords every few months
4. **Use environment-specific configs**: Different settings for dev/prod
5. **Monitor logs**: Check for unusual email activity

---

## Need Help?

- Check logs in the backend console
- Visit API docs: http://localhost:8000/docs
- Test notification status: http://localhost:8000/notifications/status
- Review `backend/email_service.py` for email logic
- Review `backend/scheduler.py` for scheduling logic

---

**Made with ❤️ for Synapse Users**

*Last Updated: November 2025*
