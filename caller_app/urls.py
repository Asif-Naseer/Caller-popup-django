from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("api/webhook/incoming-call/", views.incoming_call_webhook, name="incoming_call_webhook"),
]
from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("leads/add/",views.add_lead,name="add_lead"),
    path("api/webhook/incoming-call/", views.incoming_call_webhook, name="incoming_call_webhook"),

]