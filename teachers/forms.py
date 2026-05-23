from django import forms
from .models import Teacher


class TeacherForm(forms.ModelForm):

    class Meta:

        model=Teacher

        fields=[
            "user",
            "phone",
            "qualification"
        ]

        widgets={

            "user":
            forms.Select(
                attrs={
                    "class":"form-select"
                }
            ),

            "phone":
            forms.TextInput(
                attrs={
                    "class":"form-control"
                }
            ),

            "qualification":
            forms.TextInput(
                attrs={
                    "class":"form-control"
                }
            )

        }