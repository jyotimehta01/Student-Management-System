from django import forms
from .models import Result


class ResultForm(forms.ModelForm):
    class Meta:
        model = Result
        fields = [
            'student',
            'course',
            'exam_name',
            'marks_obtained',
            'total_marks',
            'result_date',
        ]

        widgets = {
            'student': forms.Select(attrs={
                'class': 'form-select'
            }),
            'course': forms.Select(attrs={
                'class': 'form-select'
            }),
            'exam_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter exam name'
            }),
            'marks_obtained': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0'
            }),
            'total_marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0'
            }),
            'result_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        obtained = cleaned_data.get('marks_obtained')
        total = cleaned_data.get('total_marks')

        if obtained is not None and total is not None:
            if total <= 0:
                self.add_error('total_marks', 'Total marks must be greater than zero.')
            elif obtained < 0 or obtained > total:
                self.add_error(
                    'marks_obtained',
                    'Obtained marks must be between 0 and total marks.'
                )

        return cleaned_data