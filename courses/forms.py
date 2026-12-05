from django import forms
from .models import Course


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course

        fields = [
            'course_code',
            'course_name',
            'description',
            'duration',
            'fees',
            'teacher',
        ]

        widgets = {
            'course_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course code'
            }),

            'course_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course name'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter course description'
            }),

            'duration': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: 6 Months'
            }),

            'fees': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course fees'
            }),

            'teacher': forms.Select(attrs={
                'class': 'form-select'
            }),
        }