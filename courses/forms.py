from django import forms
from .models import Course


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = [
            'code',
            'course_name',
            'credit_units'
        ]

        widgets = {
            'code': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Course Code'
                }
            ),

            'course_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Course Name'
                }
            ),

            'credit_units': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Credit Units'
                }
            ),
        }