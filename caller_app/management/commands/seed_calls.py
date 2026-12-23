from django.core.management.base import BaseCommand
from caller_app.models import Lead, CallLog


class Command(BaseCommand):
    help = "Seed sample leads and call logs"

    def handle(self, *args, **options):
        samples = [
            {
                "phone_number": "9847011122",
                "full_name": "Anjali Nair",
                "location": "Kochi",
                "parent_name": "Rajesh Nair",
                "pipeline": "Webinar",
                "summary": "Webinar attendee; asked about batch timings and fees.",
                "incoming_calls_count": 2,
                "outgoing_calls_count": 1,
                "last_handled_by": "Rahul",
            },
            {
                "phone_number": "9447022233",
                "full_name": "Muhammed Shan",
                "location": "Kozhikode",
                "parent_name": "Shanavas",
                "pipeline": "Meta Ads",
                "summary": "Meta Ads lead; asked about internship and placement support.",
                "incoming_calls_count": 1,
                "outgoing_calls_count": 3,
                "last_handled_by": "Meera",
            },
            {
                "phone_number": "9946033344",
                "full_name": "Divya Krishnan",
                "location": "Trivandrum",
                "parent_name": "Krishnan Kutty",
                "pipeline": "College Data",
                "summary": "College seminar contact; discussing with parents before joining.",
                "incoming_calls_count": 0,
                "outgoing_calls_count": 2,
                "last_handled_by": "Arun",
            },
        ]

        for item in samples:
            lead, _ = Lead.objects.update_or_create(
                phone_number=item["phone_number"],
                defaults=item,
            )
            if not lead.call_logs.exists():
                CallLog.objects.create(
                    phone_number=lead.phone_number,
                    lead=lead,
                    direction="INCOMING" if lead.incoming_calls_count else "OUTGOING",
                    handled_by=lead.last_handled_by or "Sales Agent",
                    notes="Seeded initial call record",
                )

        self.stdout.write(self.style.SUCCESS("Sample leads seeded successfully."))