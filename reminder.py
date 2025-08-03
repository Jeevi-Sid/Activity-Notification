from plyer import notification
from datetime import datetime, timezone, timedelta
from time import sleep

is_notification_sent = [0] * 24

def send_reminder(msg):
    notification.notify(
        title='⏰ Activity Reminder',
        message=msg,
        timeout=10
    )
    print(f"\n🔔 {msg}")

def countdown(seconds):
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        timer = f"⏳ Next check in: {mins:02d}:{secs:02d}"
        print(timer, end="\r")
        sleep(1)
        seconds -= 1
    print(" " * 50, end="\r")  # Clear the line after countdown

def schedule(date):
    hour = date.hour
    if hour == 13 and not is_notification_sent[hour]:
        is_notification_sent[hour] = 1
        send_reminder("🍛 Time for lunch and water!")
    elif hour == 16 and not is_notification_sent[hour]:
        is_notification_sent[hour] = 1
        send_reminder("🍪 Snack time and drink water!")
    elif hour == 18 and not is_notification_sent[hour]:
        is_notification_sent[hour] = 1
        send_reminder("💻 Time to log off from work!")
    elif 9 <= hour <= 17 and hour not in [13, 16] and not is_notification_sent[hour]:
        is_notification_sent[hour] = 1
        send_reminder("💧 Stay hydrated! Drink some water!")

if __name__ == "__main__":
    print("✅ Reminder is running... (Press Ctrl+C to stop)")
    prev_date = datetime.now(timezone.utc).astimezone() - timedelta(days=1)

    while True:
        date = datetime.now(timezone.utc).astimezone()
        if date.day != prev_date.day:
            is_notification_sent = [0] * 24
            prev_date = date

        schedule(date)
        countdown(300)  # Show timer for 5 minutes

