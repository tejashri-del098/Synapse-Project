"""
Background Scheduler for Synapse

This module runs scheduled tasks like checking for 7-day-old items
and sending email notifications.
"""

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime, timedelta
from typing import Dict, List
import logging

from email_service import get_email_service

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NotificationScheduler:
    """
    Background scheduler for sending notifications about 7-day-old items.

    Runs daily checks and sends email reminders for items created exactly 7 days ago.
    """

    def __init__(self, items_store: Dict[str, dict]):
        """
        Initialize the scheduler.

        Args:
            items_store: Reference to the main items storage dictionary
        """
        self.items_store = items_store
        self.scheduler = BackgroundScheduler()
        self.email_service = get_email_service()

    def start(self):
        """
        Start the background scheduler.

        Schedules the daily check to run every day at 9:00 AM.
        You can customize the time in the cron trigger below.
        """
        if not self.email_service.is_configured():
            logger.warning("Email service not configured. Scheduler will not start.")
            return

        # Schedule daily check at 9:00 AM
        # Customize the hour and minute as needed
        self.scheduler.add_job(
            func=self.check_and_notify,
            trigger=CronTrigger(hour=9, minute=0),  # 9:00 AM daily
            id='daily_notification_check',
            name='Check for 7-day-old items and send notifications',
            replace_existing=True
        )

        # Optional: For testing, you can also add a more frequent check
        # Uncomment the following to run every hour:
        """
        self.scheduler.add_job(
            func=self.check_and_notify,
            trigger=CronTrigger(minute=0),  # Every hour at minute 0
            id='hourly_notification_check',
            name='Hourly check for 7-day-old items (testing)',
            replace_existing=True
        )
        """

        # Optional: For immediate testing, add a one-time job
        # Uncomment to run 30 seconds after startup:
        """
        from datetime import datetime, timedelta
        run_time = datetime.now() + timedelta(seconds=30)
        self.scheduler.add_job(
            func=self.check_and_notify,
            trigger='date',
            run_date=run_time,
            id='test_notification',
            name='Test notification on startup'
        )
        """

        self.scheduler.start()
        logger.info("Notification scheduler started. Daily check at 9:00 AM.")

    def stop(self):
        """Stop the background scheduler."""
        if self.scheduler.running:
            self.scheduler.shutdown()
            logger.info("Notification scheduler stopped.")

    def check_and_notify(self):
        """
        Check for items that are exactly 7 days old and send notifications.

        This method is called by the scheduler at the configured time.
        """
        logger.info("Running scheduled check for 7-day-old items...")

        # Get items that are 7 days old
        seven_day_items = self.get_seven_day_old_items()

        if seven_day_items:
            logger.info(f"Found {len(seven_day_items)} item(s) from 7 days ago")

            # Send email notification
            success = self.email_service.send_weekly_reminder(seven_day_items)

            if success:
                logger.info("Weekly reminder email sent successfully")
            else:
                logger.error("Failed to send weekly reminder email")
        else:
            logger.info("No items found from exactly 7 days ago")

    def get_seven_day_old_items(self) -> List[Dict]:
        """
        Get all items that were created exactly 7 days ago.

        Returns:
            List[Dict]: List of items created 7 days ago
        """
        # Calculate the date range for 7 days ago
        # We want items created between 7 days ago (start of day) and 7 days ago (end of day)
        now = datetime.now()
        seven_days_ago_start = datetime(
            now.year, now.month, now.day, 0, 0, 0
        ) - timedelta(days=7)
        seven_days_ago_end = seven_days_ago_start + timedelta(days=1)

        seven_day_items = []

        for item in self.items_store.values():
            try:
                created_at = datetime.fromisoformat(item["created_at"])

                # Check if item was created 7 days ago (within the day range)
                if seven_days_ago_start <= created_at < seven_days_ago_end:
                    seven_day_items.append(item)

            except Exception as e:
                logger.error(f"Error parsing date for item {item.get('id')}: {e}")
                continue

        return seven_day_items

    def manual_check(self) -> Dict:
        """
        Manually trigger a notification check (useful for testing).

        Returns:
            Dict: Status information about the check
        """
        logger.info("Manual notification check triggered")
        seven_day_items = self.get_seven_day_old_items()

        result = {
            "items_found": len(seven_day_items),
            "items": [
                {
                    "id": item["id"],
                    "title": item["title"],
                    "created_at": item["created_at"]
                }
                for item in seven_day_items
            ],
            "email_sent": False
        }

        if seven_day_items:
            success = self.email_service.send_weekly_reminder(seven_day_items)
            result["email_sent"] = success

        return result


# Singleton instance
_notification_scheduler = None


def get_notification_scheduler(items_store: Dict[str, dict] = None) -> NotificationScheduler:
    """
    Get or create singleton notification scheduler instance.

    Args:
        items_store: Reference to items storage (required on first call)

    Returns:
        NotificationScheduler instance
    """
    global _notification_scheduler
    if _notification_scheduler is None:
        if items_store is None:
            raise ValueError("items_store must be provided on first call")
        _notification_scheduler = NotificationScheduler(items_store)
    return _notification_scheduler


# Example usage
if __name__ == "__main__":
    # Test scheduler with dummy data
    from datetime import datetime, timedelta

    # Create test items store
    test_items = {
        "1": {
            "id": "1",
            "title": "Test Item from 7 days ago",
            "content": "This is a test item created 7 days ago",
            "summary": "Test item for 7-day notification",
            "type": "Article",
            "category": "Testing",
            "created_at": (datetime.now() - timedelta(days=7)).isoformat()
        },
        "2": {
            "id": "2",
            "title": "Recent Item",
            "content": "This is a recent item",
            "summary": "Recent test item",
            "type": "Idea",
            "category": "Testing",
            "created_at": datetime.now().isoformat()
        }
    }

    # Create and test scheduler
    scheduler = NotificationScheduler(test_items)

    # Test getting 7-day-old items
    seven_day_items = scheduler.get_seven_day_old_items()
    print(f"Found {len(seven_day_items)} item(s) from 7 days ago")

    # Test manual check
    result = scheduler.manual_check()
    print(f"Manual check result: {result}")
