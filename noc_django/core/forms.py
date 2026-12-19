from django import forms
from .models import ShiftHandover, ShiftAssignment, Operator, Contact
class StyledForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "input"
class HandoverForm(StyledForm):
    class Meta:
        model = ShiftHandover
        fields = ["handover_date","shift","outgoing","incoming","summary","pending_items","status"]
        widgets = {"handover_date": forms.DateInput(attrs={"type":"date"}), "summary": forms.Textarea(attrs={"rows":4}), "pending_items": forms.Textarea(attrs={"rows":3})}
class AssignmentForm(StyledForm):
    class Meta:
        model = ShiftAssignment
        fields = ["operator","date","shift","note"]
        widgets = {"date": forms.DateInput(attrs={"type":"date"})}
class OperatorForm(StyledForm):
    class Meta:
        model = Operator
        fields = ["full_name","job_title","phone","active"]
class ContactForm(StyledForm):
    class Meta:
        model = Contact
        fields = ["name","department","phone","description"]
