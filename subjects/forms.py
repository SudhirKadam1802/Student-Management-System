from django import forms
from .models import Subject


class SubjectForm(forms.ModelForm):

    class Meta:

        model=Subject

        fields="__all__"

        widgets={

            "name":
            forms.TextInput(
                attrs={
                    "class":"form-control"
                }
            ),

            "teacher":
            forms.Select(
                attrs={
                    "class":"form-select"
                }
            ),

            "classroom":
            forms.Select(
                attrs={
                    "class":"form-select"
                }
            )

        }