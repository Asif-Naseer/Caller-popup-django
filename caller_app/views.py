from django.shortcuts import render,redirect

# Create your views here.
import json
import re
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST
from .models import Lead, CallLog


def normalize_phone(raw: str) -> str:
    digits = re.sub(r"\D", "", raw or "")
    if len(digits) > 10 and digits.startswith("91"):
        digits = digits[-10:]
    return digits


@require_GET
def dashboard(request):
    leads = Lead.objects.order_by("-updated_at")
    recent_calls = CallLog.objects.select_related("lead")[:15]
    return render(
        request,
        "caller_app/dashboard.html",
        {"leads": leads, "recent_calls": recent_calls},
    )


@csrf_exempt
@require_POST
def incoming_call_webhook(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    phone = normalize_phone(data.get("phone_number", ""))
    agent = (data.get("agent_name") or "Sales Agent 1").strip()
    record_call = bool(data.get("record_call", True))

    if not phone:
        return JsonResponse({"error": "phone_number is required"}, status=400)

    lead = Lead.objects.filter(phone_number=phone).first()

    if not lead:
        if record_call:
            CallLog.objects.create(
                phone_number=phone,
                lead=None,
                direction="INCOMING",
                handled_by=agent,
                notes="New unknown caller",
            )
        return JsonResponse({
            "status": "NEW",
            "phone_number": phone,
            "badge": "New",
            
        })

    if record_call:
        lead.incoming_calls_count += 1
        lead.last_handled_by = agent
        lead.save(update_fields=["incoming_calls_count", "last_handled_by", "updated_at"])
        CallLog.objects.create(
            phone_number=phone,
            lead=lead,
            direction="INCOMING",
            handled_by=agent,
            notes="Incoming call answered",
        )

    return JsonResponse({
        "status": "EXISTING",
        "phone_number": lead.phone_number,
        "full_name": lead.full_name,
        "location": lead.location,
        "parent_name": lead.parent_name,
        "pipeline": lead.pipeline,
        "summary": lead.summary,
        "incoming_calls_count": lead.incoming_calls_count,
        "outgoing_calls_count": lead.outgoing_calls_count,
        "last_handled_by": lead.last_handled_by,
    })

@require_POST
def add_lead(request):
    phone = normalize_phone(request.POST.get("phone_number", ""))
    full_name = (request.POST.get("full_name") or "").strip()
    location = (request.POST.get("location") or "").strip()
    parent_name = (request.POST.get("parent_name") or "").strip()
    pipeline = (request.POST.get("pipeline") or "Webinar").strip()
    summary = (request.POST.get("summary") or "").strip()
    handled_by = (request.POST.get("last_handled_by") or "Sales Agent 1").strip()

    if phone and full_name and location:
        Lead.objects.update_or_create(
            phone_number=phone,
            defaults={
                "full_name": full_name,
                "location": location,
                "parent_name": parent_name,
                "pipeline": pipeline,
                "summary": summary or "Added from dashboard.",
                "last_handled_by": handled_by,
            },
        )
    return redirect("dashboard")
