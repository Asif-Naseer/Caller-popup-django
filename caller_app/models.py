from django.db import models

# Create your models here.



class Lead(models.Model):
    PIPELINE_CHOICES = [
        ("Webinar", "Webinar"),
        ("Seminar", "Seminar"),
        ("Meta Ads", "Meta Ads"),
        ("College Data", "College Data"),
        ("Admissions", "Admissions"),
    ]

    phone_number = models.CharField(max_length=20, unique=True, db_index=True)
    full_name = models.CharField(max_length=120)
    location = models.CharField(max_length=120)
    parent_name = models.CharField(max_length=120, blank=True)
    pipeline = models.CharField(max_length=40, choices=PIPELINE_CHOICES)
    summary = models.TextField()
    incoming_calls_count = models.PositiveIntegerField(default=0)
    outgoing_calls_count = models.PositiveIntegerField(default=0)
    last_handled_by = models.CharField(max_length=100, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name} ({self.phone_number})"


class CallLog(models.Model):
    DIRECTION_CHOICES = [
        ("INCOMING", "Incoming"),
        ("OUTGOING", "Outgoing"),
    ]

    phone_number = models.CharField(max_length=20, db_index=True)
    lead = models.ForeignKey(
        Lead, on_delete=models.SET_NULL, null=True, blank=True, related_name="call_logs"
    )
    direction = models.CharField(max_length=10, choices=DIRECTION_CHOICES)
    handled_by = models.CharField(max_length=100, default="Sales Agent 1")
    notes = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]