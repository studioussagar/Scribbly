from datetime import timedelta
from django.utils import timezone
from review_center.models import AgentDecision
from review_center.models import WriterApplication

class ConfirmationScheduler:
    def __init__(self, application: WriterApplication):
        self.application = application

    def schedule(self):
        decision = AgentDecision.objects.get(
            application=self.application
        )

        recommendation = decision.recommendation

        if recommendation == "approve":
            delay = timedelta(hours=24)

        elif recommendation == "reject":
            delay = timedelta(hours=1)

        elif recommendation == "escalate":
            self.application.confirmation_due_at = None
            self.application.save(
                update_fields=["confirmation_due_at"]
            )
            return None

        else:
            raise ValueError(f"Unsupported recommendation: {recommendation}")

        due_at = decision.created_at + delay

        self.application.confirmation_due_at = due_at
        self.application.save(
            update_fields=["confirmation_due_at"]
        )

        return due_at
