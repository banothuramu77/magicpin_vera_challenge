from datetime import datetime, timedelta


class SuppressionEngine:

    def should_send(self, merchant, trigger):

        history = merchant.get("conversation_history", [])

        suppression_key = trigger.get("suppression_key")

        if not suppression_key:
            return True

        now = datetime.utcnow()

        for item in history:

            if item.get("suppression_key") != suppression_key:
                continue

            sent_at = item.get("sent_at")

            if not sent_at:
                continue

            try:

                sent_time = datetime.fromisoformat(
                    sent_at.replace("Z", "")
                )

                if now - sent_time < timedelta(hours=24):
                    return False

            except Exception:
                pass

        return True


suppression_engine = SuppressionEngine()