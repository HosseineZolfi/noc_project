from django.db import models
from django.contrib.auth.models import User

class Operator(models.Model):
    SHIFT_CHOICES = [("morning","صبح"),("evening","عصر"),("night","شب")]
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="operator_profile")
    full_name = models.CharField("نام و نام خانوادگی", max_length=120)
    job_title = models.CharField("سمت", max_length=100, blank=True, default="اپراتور NOC")
    phone = models.CharField("شماره تماس", max_length=30, blank=True)
    active = models.BooleanField("فعال", default=True)
    class Meta:
        ordering = ["full_name"]
        verbose_name = "اپراتور"
        verbose_name_plural = "اپراتورها"
    def __str__(self): return self.full_name

class ShiftHandover(models.Model):
    STATUS = [("pending","در انتظار تأیید"),("accepted","تأیید شده"),("rejected","نیازمند پیگیری")]
    code = models.CharField("شناسه", max_length=30, unique=True, blank=True)
    handover_date = models.DateField("تاریخ تحویل")
    shift = models.CharField("شیفت", max_length=20, choices=Operator.SHIFT_CHOICES)
    outgoing = models.ForeignKey(Operator, on_delete=models.PROTECT, related_name="handovers_out", verbose_name="تحویل‌دهنده")
    incoming = models.ForeignKey(Operator, on_delete=models.PROTECT, related_name="handovers_in", verbose_name="تحویل‌گیرنده")
    summary = models.TextField("شرح وضعیت و موارد تحویلی")
    pending_items = models.TextField("موارد نیازمند پیگیری", blank=True)
    status = models.CharField("وضعیت", max_length=20, choices=STATUS, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-handover_date", "-created_at"]
        verbose_name = "تحویل شیفت"
        verbose_name_plural = "تحویل‌های شیفت"
    def save(self, *args, **kwargs):
        if not self.code: self.code = "HO-" + self.handover_date.strftime("%Y%m%d") + "-" + str(ShiftHandover.objects.count()+1).zfill(4)
        super().save(*args, **kwargs)
    def __str__(self): return self.code

class ShiftAssignment(models.Model):
    operator = models.ForeignKey(Operator, on_delete=models.CASCADE, related_name="assignments", verbose_name="اپراتور")
    date = models.DateField("تاریخ")
    shift = models.CharField("شیفت", max_length=20, choices=Operator.SHIFT_CHOICES + [("off","تعطیل")])
    note = models.CharField("توضیحات", max_length=200, blank=True)
    class Meta:
        ordering = ["date", "operator__full_name"]
        unique_together = ("operator", "date")
        verbose_name = "برنامه شیفت"
        verbose_name_plural = "برنامه شیفت‌ها"
    def __str__(self): return f"{self.operator} - {self.date}"

class Contact(models.Model):
    name = models.CharField("نام", max_length=120)
    department = models.CharField("واحد", max_length=100, blank=True)
    phone = models.CharField("شماره تماس", max_length=30)
    description = models.CharField("توضیحات", max_length=200, blank=True)
    class Meta:
        ordering = ["name"]
        verbose_name = "مخاطب"
        verbose_name_plural = "دفترچه تلفن"
    def __str__(self): return self.name

class Activity(models.Model):
    title = models.CharField("عنوان", max_length=180)
    description = models.TextField("شرح", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "فعالیت"
        verbose_name_plural = "فعالیت‌ها"
