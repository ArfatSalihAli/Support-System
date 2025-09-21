from django import forms
from .models import Ticket

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['title', 'description', 'priority', 'department']
        labels = {
            'title': 'Ticket Title',
            'description': 'Problem Description',
            'priority': 'Priority Level',
            'department': 'Department',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter a brief title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Describe your issue in detail'}),
            'priority': forms.Select(attrs={'class': 'form-control'}),
        }
