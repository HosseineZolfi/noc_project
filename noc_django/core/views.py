from datetime import date, timedelta
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from django.shortcuts import render, redirect, get_object_or_404
from .models import ShiftHandover, ShiftAssignment, Operator, Contact, Activity
from .forms import HandoverForm, AssignmentForm, OperatorForm, ContactForm

@login_required
def dashboard(request):
    today = date.today()
    context = {
      "today": today, "operators_count": Operator.objects.filter(active=True).count(),
      "handover_count": ShiftHandover.objects.filter(handover_date=today).count(),
      "pending_count": ShiftHandover.objects.filter(status="pending").count(),
      "assignments": ShiftAssignment.objects.filter(date=today).select_related("operator"),
      "recent_handovers": ShiftHandover.objects.select_related("outgoing","incoming")[:6],
      "activities": Activity.objects.all()[:5],
    }
    return render(request, "core/dashboard.html", context)

@login_required
def handovers(request):
    qs = ShiftHandover.objects.select_related("outgoing","incoming")
    q = request.GET.get("q","")
    if q: qs = qs.filter(code__icontains=q) | qs.filter(summary__icontains=q)
    return render(request,"core/handovers.html",{"items":qs,"q":q})
@login_required
def handover_create(request):
    form = HandoverForm(request.POST or None)
    if form.is_valid():
        obj=form.save(); Activity.objects.create(title=f"ثبت تحویل شیفت {obj.code}")
        messages.success(request,"تحویل شیفت با موفقیت ثبت شد."); return redirect("handovers")
    return render(request,"core/form.html",{"form":form,"title":"ثبت تحویل شیفت","back":"handovers"})
@login_required
def handover_edit(request,pk):
    obj=get_object_or_404(ShiftHandover,pk=pk); form=HandoverForm(request.POST or None,instance=obj)
    if form.is_valid(): form.save(); messages.success(request,"اطلاعات ویرایش شد."); return redirect("handovers")
    return render(request,"core/form.html",{"form":form,"title":"ویرایش تحویل شیفت","back":"handovers"})
@login_required
def handover_delete(request,pk):
    obj=get_object_or_404(ShiftHandover,pk=pk)
    if request.method=="POST": obj.delete(); messages.success(request,"رکورد حذف شد.")
    return redirect("handovers")

@login_required
def schedule(request):
    month=request.GET.get("month",date.today().strftime("%Y-%m"))
    try: year,mon=map(int,month.split("-"))
    except: year,mon=date.today().year,date.today().month
    start=date(year,mon,1)
    end=date(year+1,1,1) if mon==12 else date(year,mon+1,1)
    days=[]; d=start
    while d<end: days.append(d); d+=timedelta(days=1)
    operators=Operator.objects.filter(active=True)
    assignments=ShiftAssignment.objects.filter(date__gte=start,date__lt=end).select_related("operator")
    matrix={ (a.operator_id,a.date):a for a in assignments }
    return render(request,"core/schedule.html",{"days":days,"operators":operators,"matrix":matrix,"month":month,"assignments":assignments})
@login_required
def assignment_create(request):
    form=AssignmentForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,"برنامه شیفت ذخیره شد."); return redirect("schedule")
    return render(request,"core/form.html",{"form":form,"title":"ثبت برنامه شیفت","back":"schedule"})
@login_required
def assignment_delete(request,pk):
    obj=get_object_or_404(ShiftAssignment,pk=pk)
    if request.method=="POST": obj.delete()
    return redirect("schedule")

@login_required
def operators(request):
    return render(request,"core/operators.html",{"items":Operator.objects.all()})
@login_required
def operator_create(request):
    form=OperatorForm(request.POST or None)
    if form.is_valid(): form.save(); return redirect("operators")
    return render(request,"core/form.html",{"form":form,"title":"افزودن اپراتور","back":"operators"})
@login_required
def operator_edit(request,pk):
    obj=get_object_or_404(Operator,pk=pk); form=OperatorForm(request.POST or None,instance=obj)
    if form.is_valid(): form.save(); return redirect("operators")
    return render(request,"core/form.html",{"form":form,"title":"ویرایش اپراتور","back":"operators"})
@login_required
def contacts(request):
    return render(request,"core/contacts.html",{"items":Contact.objects.all()})
@login_required
def contact_create(request):
    form=ContactForm(request.POST or None)
    if form.is_valid(): form.save(); return redirect("contacts")
    return render(request,"core/form.html",{"form":form,"title":"افزودن مخاطب","back":"contacts"})
@login_required
def performance(request):
    stats=Operator.objects.annotate(total_shifts=Count("assignments"), total_handovers=Count("handovers_out"))
    return render(request,"core/performance.html",{"stats":stats,"pending":ShiftHandover.objects.filter(status="pending").count(),"accepted":ShiftHandover.objects.filter(status="accepted").count()})
