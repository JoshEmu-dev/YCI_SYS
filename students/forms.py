from django import forms
from .models import Student
import re


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'reg_no',
            'first_name',
            'last_name',
            'gender',
            'date_of_birth',
            'email',
            'phone_number',
            'intake',
            'programme',
            'academic_year',
            'semester',
            'year_of_study',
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

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Email Address'
                }
            ),

            'phone_number': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': '+256789654452',
                    'pattern': r'^\+\d{10,15}$',
                    'title': 'Enter phone number with country code.'
                }
            ),

            'intake': forms.Select(
                attrs={
                    'class': 'form-select'
                    }
            ),
            'programme': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'academic_year': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'semester': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'year_of_study': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Year of Study'
                }
            ),
        }

    def clean_phone_number(self):
        phone = self.cleaned_data.get('phone_number')

        if phone:
            pattern = r'^\+\d{10,15}$'

            if not re.match(pattern, phone):
                raise forms.ValidationError(
                    'Enter a valid phone number with country code.'
                )

        return phone

    def clean(self):
        cleaned_data = super().clean()

        programme = cleaned_data.get('programme')
        year_of_study = cleaned_data.get('year_of_study')

        if programme and year_of_study:

            if year_of_study > programme.duration_years:

                raise forms.ValidationError(
                    f"This programme lasts only "
                    f"{programme.duration_years} year(s)."
                )

        return cleaned_data