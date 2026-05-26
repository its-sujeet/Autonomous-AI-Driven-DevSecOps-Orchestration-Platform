import httpx
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)

class NotificationService:
    def __init__(self):
        self.webhook_url = settings.NOTIFICATION_WEBHOOK_URL

    async def send_alert(self, scan_id: int, target: str, summary: str):
        if not self.webhook_url:
            logger.info("No webhook URL configured for notifications.")
            return

        payload = {
            "text": f"🚨 *Sentinel Alert: Critical Finding*\n*Scan ID:* {scan_id}\n*Target:* {target}\n*Summary:* {summary[:500]}...",
            "username": "Sentinel Bot",
            "icon_emoji": ":shield:"
        }

        try:
            async with httpx.AsyncClient() as client:
                await client.post(self.webhook_url, json=payload)
        except Exception as e:
            logger.error(f"Failed to send notification: {e}")

notification_service = NotificationService()
