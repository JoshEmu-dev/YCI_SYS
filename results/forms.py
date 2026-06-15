from django import forms
from .models import Result


class ResultForm(forms.ModelForm):

    class Meta:
        model = Result

        fields = [
            'student',
            'course_unit',
            'semester',
            'coursework1',
            'coursework2',
            'coursework3',
            'coursework4',
            'test',
            'exam',
        ]

        widgets = {

            'coursework1': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.5',
                    'min': '0',
                    'max': '15'
                }
            ),

            'coursework2': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.5',
                    'min': '0',
                    'max': '15'
                }
            ),

            'coursework3': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.5',
                    'min': '0',
                    'max': '15'
                }
            ),

            'coursework4': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.5',
                    'min': '0',
                    'max': '15'
                }
            ),

            'test': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.5',
                    'min': '0',
                    'max': '15'
                }
            ),

            'exam': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.5',
                    'min': '0',
                    'max': '70'
                }
            ),
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        if not self.instance.pk:

            self.fields['coursework1'].initial = ''
            self.fields['coursework2'].initial = ''
            self.fields['coursework3'].initial = ''
            self.fields['coursework4'].initial = ''

            self.fields['test'].initial = ''
            self.fields['exam'].initial = ''

    def clean(self):

        cleaned_data = super().clean()

        cw1 = cleaned_data.get('coursework1') or 0
        cw2 = cleaned_data.get('coursework2') or 0
        cw3 = cleaned_data.get('coursework3') or 0
        cw4 = cleaned_data.get('coursework4') or 0

        test = cleaned_data.get('test') or 0
        exam = cleaned_data.get('exam') or 0

        # each coursework is out of 15
        for mark in [cw1, cw2, cw3, cw4]:

            if mark < 0 or mark > 15:
                raise forms.ValidationError(
                    "Each coursework mark must be between 0 and 15."
                )

        if test < 0 or test > 15:
            raise forms.ValidationError(
                "Test mark must be between 0 and 15."
            )

        if exam < 0 or exam > 70:
            raise forms.ValidationError(
                "Exam mark must be between 0 and 70."
            )

        return cleaned_data