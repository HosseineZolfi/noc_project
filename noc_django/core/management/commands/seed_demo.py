from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from core.models import Operator, Contact, ShiftAssignment, ShiftHandover
from datetime import timedelta
class Command(BaseCommand):
    help="Create sample NOC data and a demo admin account"
    def handle(self,*args,**kwargs):
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin","admin@example.com","Admin12345!")
        names=["امیرحسین رفیعی","آرمان کریمی","فاطمه محمدی","حسین عبادی","مهدی رضایی"]
        ops=[]
        for n in names:
            o,_=Operator.objects.get_or_create(full_name=n,defaults={"job_title":"اپراتور NOC","phone":"09120000000"})
            ops.append(o)
        today=timezone.localdate()
        for i,o in enumerate(ops):
            ShiftAssignment.objects.get_or_create(operator=o,date=today,defaults={"shift":["morning","evening","night","off","morning"][i]})
        Contact.objects.get_or_create(name="پشتیبانی شبکه",defaults={"department":"شبکه","phone":"02100000000"})
        if not ShiftHandover.objects.exists():
            ShiftHandover.objects.create(handover_date=today,shift="morning",outgoing=ops[0],incoming=ops[1],summary="وضعیت سرویس‌ها پایدار است. موارد مانیتورینگ بررسی شد.",pending_items="پیگیری هشدار لینک پشتیبان",status="pending")
        self.stdout.write(self.style.SUCCESS("Demo data created. Login: admin / Admin12345!"))
