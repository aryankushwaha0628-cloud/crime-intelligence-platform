from django import forms
from .models import Crime, Officer, Suspect, Evidence, TimelineEvent


class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        widget_class = (
            "w-full rounded-xl border border-slate-700 "
            "bg-slate-900/90 px-4 py-3 text-sm text-slate-100 "
            "outline-none focus:border-amber-500 focus:ring-2 "
            "focus:ring-amber-500/20 transition"
        )
        for name, field in self.fields.items():
            attrs = field.widget.attrs
            existing_classes = attrs.get("class", "")
            attrs["class"] = f"{existing_classes} {widget_class}".strip()
            if "date" in name.lower():
                field.widget = forms.DateInput(attrs={"type": "date", **attrs})
            else:
                field.widget.attrs = attrs


class CrimeForm(StyledModelForm):
    class Meta:
        model = Crime
        exclude = ["crime_id"]


class OfficerForm(StyledModelForm):
    class Meta:
        model = Officer
        exclude = ["officer_id", "user"]


class SuspectForm(StyledModelForm):
    class Meta:
        model = Suspect
        exclude = ["suspect_id"]


class EvidenceForm(StyledModelForm):
    class Meta:
        model = Evidence
        exclude = ["evidence_id", "upload_date"]


class TimelineEventForm(StyledModelForm):
    class Meta:
        model = TimelineEvent
        exclude = ["event_id", "created_at"]


class CSVImportForm(forms.Form):
    csv_file = forms.FileField(widget=forms.FileInput(attrs={
        "class": "w-full rounded-xl border border-slate-700 bg-slate-900/90 px-4 py-3 text-sm text-slate-100"
    }))