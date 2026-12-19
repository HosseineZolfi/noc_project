from django.urls import path
from . import views
urlpatterns = [
 path("", views.dashboard, name="dashboard"),
 path("handovers/", views.handovers, name="handovers"),
 path("handovers/new/", views.handover_create, name="handover_create"),
 path("handovers/<int:pk>/edit/", views.handover_edit, name="handover_edit"),
 path("handovers/<int:pk>/delete/", views.handover_delete, name="handover_delete"),
 path("schedule/", views.schedule, name="schedule"),
 path("schedule/new/", views.assignment_create, name="assignment_create"),
 path("schedule/<int:pk>/delete/", views.assignment_delete, name="assignment_delete"),
 path("operators/", views.operators, name="operators"),
 path("operators/new/", views.operator_create, name="operator_create"),
 path("operators/<int:pk>/edit/", views.operator_edit, name="operator_edit"),
 path("contacts/", views.contacts, name="contacts"),
 path("contacts/new/", views.contact_create, name="contact_create"),
 path("performance/", views.performance, name="performance"),
]
