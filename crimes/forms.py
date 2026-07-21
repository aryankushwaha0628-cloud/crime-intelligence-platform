from django import forms
from .models import Crime
from .models import Crime, Officer
from .models import Crime, Officer, Suspect


class CrimeForm(forms.ModelForm):
    class Meta:
        model = Crime
        exclude = ["crime_id"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        widget_class = (
            "w-full rounded-xl border border-slate-700 "
            "bg-slate-900/80 px-4 py-3 text-sm text-slate-100 "
            "outline-none focus:border-indigo-500 focus:ring-2 "
            "focus:ring-indigo-500/20"
        )
        for name, field in self.fields.items():
            attrs = field.widget.attrs
            existing_classes = attrs.get("class", "")
            attrs["class"] = f"{existing_classes} {widget_class}".strip()
            if name == "date":
                field.widget = forms.DateInput(
                    attrs={"type": "date", **attrs}
                )
            else:
                field.widget.attrs = attrs

class OfficerForm(forms.ModelForm):

    class Meta:
        model = Officer
        exclude = ["officer_id"]
        
class SuspectForm(forms.ModelForm):

    class Meta:
        model = Suspect
        exclude = ["suspect_id"]
        
from django import forms


class CSVImportForm(forms.Form):
    csv_file = forms.FileField()
    