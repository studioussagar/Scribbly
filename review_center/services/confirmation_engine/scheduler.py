from datetime import timedelta
from django.utils import timezone
from review_center.models import AgentDecision

class Schedule:
    def __init__(self):
        ...

    def schedule(application):
        decision = AgentDecision.objects.get(application =  application)