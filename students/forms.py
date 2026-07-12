from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'student_class', 'reason', 'debt', 'bad_grades', 'remarks', 'photo']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Ім'я учня"}),
            'student_class': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Клас або курс'}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Причина додавання'}),
            'bad_grades': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'напр.: 2, 3, 2'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': "напр.: запізнення на урок, грубість до вчителя"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # борг не обов'язково вказувати
        self.fields['debt'].required = False
        self.fields['bad_grades'].required = False
        self.fields['remarks'].required = False
