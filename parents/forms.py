from django import forms
from .models import Parent


class ParentForm(forms.ModelForm):

    class Meta:
        model = Parent

        fields = [
            'student',
            'full_name',
            'relationship',
            'phone',
            'email'
        ]