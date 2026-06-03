from django import forms
from .models import Lecturer


class LecturerForm(forms.ModelForm):

    class Meta:

        model = Lecturer

        exclude = ['staff_id']

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs.update({
                'class': 'form-control'
            })