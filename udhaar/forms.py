from django import forms
from .models import Udhaar

class UdhaarForm(forms.ModelForm):
    

    class Meta:
        model = Udhaar
        fields = ['friend_name', 'amount', 'note', 'date_given']
