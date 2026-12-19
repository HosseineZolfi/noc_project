from django.contrib import admin
from .models import Operator, ShiftHandover, ShiftAssignment, Contact, Activity
admin.site.register([Operator, ShiftHandover, ShiftAssignment, Contact, Activity])
