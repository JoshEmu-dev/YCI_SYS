from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'reg_no',
            'first_name',
            'last_name',
            'gender',
            'date_of_birth',
            'programme',
            'year_of_study'
        ]

        widgets = {

            'reg_no': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Registration Number'
                }
            ),

            'first_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter First Name'
                }
            ),

            'last_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Last Name'
                }
            ),

            'gender': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'date_of_birth': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),

            'programme': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Programme'
                }
            ),

            'year_of_study': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Year of Study'
                }
            ),
        }