from django import forms

from .models import Visitor


class NameForm(forms.ModelForm):
    class Meta:
        model = Visitor
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "placeholder": "Введите ваше имя",
                    "class": "input-text",
                    "autocomplete": "off",
                }
            )
        }
        labels = {"name": "Имя"}

    def clean_name(self):
        name = self.cleaned_data.get("name", "").strip()
        if not name:
            raise forms.ValidationError("Пожалуйста, введите имя.")
        return name
