from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:

        model = Student

        fields = [
            "user",
            "roll_no",
            "classroom"
        ]

        widgets = {

            "user":
            forms.Select(
                attrs={
                    "class":"form-select"
                }
            ),

            "roll_no":
            forms.NumberInput(
                attrs={
                    "class":"form-control"
                }
            ),

            "classroom":
            forms.Select(
                attrs={
                    "class":"form-select"
                }
            )

        }