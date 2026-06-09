"""
Example email configuration.

This file is only a placeholder showing how a reporting workflow could be
configured. Do not store real passwords, API keys, SMTP credentials, or private
business emails in a public GitHub repository.
"""

EMAIL_CONFIG = {
    "sender": "reports@example.com",
    "recipients": ["manager@example.com"],
    "subject": "Weekly Sales Report",
    "send_email": False,
}
