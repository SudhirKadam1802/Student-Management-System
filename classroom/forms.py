from django import forms
from .models import ClassRoom


class ClassForm(forms.ModelForm):

    class Meta:

        model=ClassRoom

        fields="__all__"

        widgets={

            "name":
            forms.TextInput(
                attrs={
                    "class":"form-control"
                }
            ),

            "section":
            forms.TextInput(
                attrs={
                    "class":"form-control"
                }
            )

        }