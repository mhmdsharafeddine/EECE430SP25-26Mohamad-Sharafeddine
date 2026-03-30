from django import forms
from .models import VolleyPlayer


DATE_WIDGET = forms.DateInput(
    format='%Y-%m-%d',
    attrs={
        'type': 'date',
        'placeholder': 'mm/dd/yyyy',
    }
)


class CreateVolleyPlayerForm(forms.ModelForm):
    class Meta:
        model = VolleyPlayer
        fields = ['player_id', 'name', 'family_name', 'father_name', 'mother_name', 'birthday', 'date_joined', 'position', 'salary', 'contact_person', 'phone_number', 'email']
        widgets = {
            'birthday': DATE_WIDGET,
            'date_joined': DATE_WIDGET,
        }

class UpdateVolleyPlayerForm(forms.ModelForm):
    class Meta:
        model = VolleyPlayer
        fields = [
            'name',
            'family_name',
            'father_name',
            'mother_name',
            'birthday',
            'date_joined',
            'position',
            'salary',
            'contact_person',
            'phone_number',
            'email'
        ]
        widgets = {
            'birthday': DATE_WIDGET,
            'date_joined': DATE_WIDGET,
        }


class DeleteVolleyPlayerForm(forms.Form):
    player_id = forms.IntegerField()


class ReadVolleyPlayerForm(forms.Form):
    player_id = forms.IntegerField()
