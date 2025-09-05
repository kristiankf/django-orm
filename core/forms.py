from django import forms
from core.models import Restaurant

class RatingForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ('name', 'website', 'date_opened', 'latitude', 'longitude', 'restaurant_type')