from django import forms
from .models import WasteListing

class WasteListingForm(forms.ModelForm):
    class Meta:
        model = WasteListing
        fields = ['category', 'title', 'description', 'quantity', 'location', 'price']
