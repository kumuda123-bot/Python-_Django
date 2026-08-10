from django import forms
from .models import Product, Category, Order, Customer, Brand

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
    subject = forms.CharField(max_length=200, required=False)  # Optional subject field