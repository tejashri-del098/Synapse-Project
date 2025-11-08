"""
Email Notification Service for Synapse

This module handles email notifications for weekly reminders when items are 7 days old.
Supports SMTP email sending with HTML templates.
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import os
from dotenv import load_dotenv

load_dotenv()


class EmailService:
    """
    Service for sending email notifications.

    Supports multiple email providers:
    - Gmail
    - Outlook
    - SendGrid
    - Custom SMTP servers
    """

    def __init__(self):
        """Initialize email service with configuration from environment variables."""
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.sender_email = os.getenv("SENDER_EMAIL", "")
        self.sender_password = os.getenv("SENDER_PASSWORD", "")
        self.sender_name = os.getenv("SENDER_NAME", "Synapse Notifications")

        # Notification settings
        self.recipient_email = os.getenv("RECIPIENT_EMAIL", self.sender_email)
        self.enabled = os.getenv("EMAIL_NOTIFICATIONS_ENABLED", "false").lower() == "true"

    def is_configured(self) -> bool:
        """
        Check if email service is properly configured.

        Returns:
            bool: True if all required settings are present
        """
        return bool(
            self.smtp_server and
            self.smtp_port and
            self.sender_email and
            self.sender_password and
            self.enabled
        )

    def send_email(
        self,
        to_email: str,
        subject: str,
        html_body: str,
        text_body: Optional[str] = None
    ) -> bool:
        """
        Send an email using SMTP.

        Args:
            to_email: Recipient email address
            subject: Email subject line
            html_body: HTML content of the email
            text_body: Plain text fallback (optional)

        Returns:
            bool: True if email was sent successfully, False otherwise
        """
        if not self.is_configured():
            print("Email service not configured. Skipping email send.")
            return False

        try:
            # Create message container
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = f"{self.sender_name} <{self.sender_email}>"
            message["To"] = to_email

            # Add plain text version if provided
            if text_body:
                part1 = MIMEText(text_body, "plain")
                message.attach(part1)

            # Add HTML version
            part2 = MIMEText(html_body, "html")
            message.attach(part2)

            # Connect to SMTP server and send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # Secure the connection
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)

            print(f"Email sent successfully to {to_email}")
            return True

        except Exception as e:
            print(f"Failed to send email: {e}")
            return False

    def send_weekly_reminder(self, items: List[Dict]) -> bool:
        """
        Send a weekly reminder email for items that are 7 days old.

        Args:
            items: List of item dictionaries containing title, content, summary, etc.

        Returns:
            bool: True if email was sent successfully
        """
        if not items:
            print("No items to send in weekly reminder")
            return False

        subject = f"📅 Weekly Reminder: {len(items)} item(s) from a week ago"

        # Generate HTML email body
        html_body = self._generate_reminder_email_html(items)

        # Generate plain text fallback
        text_body = self._generate_reminder_email_text(items)

        return self.send_email(
            to_email=self.recipient_email,
            subject=subject,
            html_body=html_body,
            text_body=text_body
        )

    def _generate_reminder_email_html(self, items: List[Dict]) -> str:
        """
        Generate HTML email template for weekly reminder.

        Args:
            items: List of item dictionaries

        Returns:
            str: HTML email content
        """
        items_html = ""
        for item in items:
            items_html += f"""
            <div style="background-color: #f9fafb; border-left: 4px solid #8b5cf6; padding: 16px; margin-bottom: 16px; border-radius: 4px;">
                <h3 style="margin: 0 0 8px 0; color: #1f2937; font-size: 18px;">
                    {item.get('title', 'Untitled')}
                </h3>
                <p style="margin: 0 0 8px 0; color: #6b7280; font-size: 14px;">
                    <strong>Type:</strong> {item.get('type', 'N/A')} |
                    <strong>Category:</strong> {item.get('category', 'N/A')}
                </p>
                <p style="margin: 0; color: #4b5563; font-size: 14px; line-height: 1.5;">
                    {item.get('summary', item.get('content', '')[:200] + '...')}
                </p>
                <p style="margin: 8px 0 0 0; color: #9ca3af; font-size: 12px;">
                    Created: {self._format_date(item.get('created_at', ''))}
                </p>
            </div>
            """

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
        </head>
        <body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; margin: 0; padding: 0; background-color: #f3f4f6;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <!-- Header -->
                <div style="background: linear-gradient(to right, #9333ea, #4f46e5); padding: 24px; border-radius: 8px 8px 0 0; text-align: center;">
                    <h1 style="margin: 0; color: white; font-size: 28px;">Synapse</h1>
                    <p style="margin: 8px 0 0 0; color: #e9d5ff; font-size: 16px;">Your Weekly Knowledge Reminder</p>
                </div>

                <!-- Content -->
                <div style="background-color: white; padding: 24px; border-radius: 0 0 8px 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
                    <h2 style="margin: 0 0 16px 0; color: #1f2937; font-size: 20px;">
                        📅 Items from a Week Ago
                    </h2>
                    <p style="margin: 0 0 24px 0; color: #6b7280; font-size: 16px; line-height: 1.5;">
                        Here are the knowledge items you added exactly 7 days ago. Take a moment to review them!
                    </p>

                    <!-- Items List -->
                    {items_html}

                    <!-- Footer -->
                    <div style="margin-top: 32px; padding-top: 24px; border-top: 1px solid #e5e7eb; text-align: center;">
                        <p style="margin: 0 0 8px 0; color: #6b7280; font-size: 14px;">
                            This is an automated reminder from your Synapse knowledge management system.
                        </p>
                        <p style="margin: 0; color: #9ca3af; font-size: 12px;">
                            To disable these notifications, update your email settings in the application.
                        </p>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        return html

    def _generate_reminder_email_text(self, items: List[Dict]) -> str:
        """
        Generate plain text email for weekly reminder.

        Args:
            items: List of item dictionaries

        Returns:
            str: Plain text email content
        """
        text = "SYNAPSE - WEEKLY KNOWLEDGE REMINDER\n"
        text += "=" * 60 + "\n\n"
        text += f"Items from a Week Ago ({len(items)} item(s))\n\n"

        for i, item in enumerate(items, 1):
            text += f"{i}. {item.get('title', 'Untitled')}\n"
            text += f"   Type: {item.get('type', 'N/A')} | Category: {item.get('category', 'N/A')}\n"
            text += f"   Summary: {item.get('summary', item.get('content', '')[:150])}\n"
            text += f"   Created: {self._format_date(item.get('created_at', ''))}\n\n"

        text += "-" * 60 + "\n"
        text += "This is an automated reminder from Synapse.\n"
        text += "To disable these notifications, update your settings.\n"

        return text

    def _format_date(self, date_str: str) -> str:
        """
        Format ISO date string to human-readable format.

        Args:
            date_str: ISO format date string

        Returns:
            str: Formatted date string
        """
        try:
            dt = datetime.fromisoformat(date_str)
            return dt.strftime("%B %d, %Y at %I:%M %p")
        except:
            return date_str

    def test_connection(self) -> bool:
        """
        Test email connection and configuration.

        Returns:
            bool: True if connection successful
        """
        if not self.is_configured():
            print("Email service not configured")
            return False

        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=10) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
            print("Email connection test successful")
            return True
        except Exception as e:
            print(f"Email connection test failed: {e}")
            return False


# Singleton instance
_email_service = None


def get_email_service() -> EmailService:
    """
    Get or create singleton email service instance.

    Returns:
        EmailService instance
    """
    global _email_service
    if _email_service is None:
        _email_service = EmailService()
    return _email_service


# Example usage
if __name__ == "__main__":
    service = get_email_service()

    # Test configuration
    print(f"Email service configured: {service.is_configured()}")
    print(f"Notifications enabled: {service.enabled}")

    # Test connection
    if service.is_configured():
        service.test_connection()

        # Test sending a reminder (with sample data)
        sample_items = [
            {
                "title": "Introduction to FastAPI",
                "content": "FastAPI is a modern web framework for building APIs with Python...",
                "summary": "A modern Python framework for building high-performance APIs with type hints.",
                "type": "Article",
                "category": "Technology",
                "created_at": (datetime.now() - timedelta(days=7)).isoformat()
            }
        ]

        service.send_weekly_reminder(sample_items)
