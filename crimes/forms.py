from django import forms
from .models import Crime
from .models import Crime, Officer
from .models import Crime, Officer, Suspect


class CrimeForm(forms.ModelForm):
    class Meta:
        model = Crime
        fields = "__all__"
        
class OfficerForm(forms.ModelForm):

    class Meta:
        model = Officer
        fields = "__all__"
        
class SuspectForm(forms.ModelForm):

    class Meta:
        model = Suspect
        fields = "__all__"
        
from django import forms


class CSVImportForm(forms.Form):
    csv_file = forms.FileField()
    