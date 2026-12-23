from django.contrib import admin

# Register your models here.
from .models import Lead, CallLog


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = (
        "phone_number",
        "full_name",
        "location",
        "pipeline",
        "incoming_calls_count",
        "outgoing_calls_count",
        "last_handled_by",
    )
    search_fields = ("phone_number", "full_name", "location")
    list_filter = ("pipeline",)


@admin.register(CallLog)
class CallLogAdmin(admin.ModelAdmin):
    list_display = ("phone_number", "direction", "handled_by", "lead", "created_at")
    list_filter = ("direction", "handled_by")
    search_fields = ("phone_number",)
