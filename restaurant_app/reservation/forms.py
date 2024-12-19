from django import forms
from .models import Reservation, Table
from pprint import pprint
from inspect import getmembers


class TableForm(forms.ModelForm):
    class Meta:
        model = Table  # Specify the model the form is based on
        fields = ['name', 'size']  # Specify which fields to include in the form

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['autocomplete'] = 'off'

    def clean(self):
        cleaned_data = super().clean()
        size = cleaned_data.get('size')

        if size < 0:
            raise forms.ValidationError("Give real size")


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation  # Specify the model the form is based on
        fields = ['table', 'start_hour', 'end_hour', 'client_name', 'client_phone', 'date']  # Specify which fields to include in the form
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),  # This will render an HTML5 date picker in most browsers
        }


    def clean(self):
        cleaned_data = super().clean()
        start_hour = cleaned_data.get('start_hour')
        end_hour = cleaned_data.get('end_hour')

        if start_hour > 24 or start_hour < 0:
            raise forms.ValidationError("Give real starting hour")
        
        if end_hour > 24 or end_hour < 0:
            raise forms.ValidationError("Give real ending hour")

        id =cleaned_data.get('table')
        reservations = Reservation.objects.all().filter(date=self.cleaned_data.get('date'))

        for reservation in reservations:
            if reservation.table == id:
                if start_hour > reservation.start_hour and start_hour < reservation.end_hour:
                    raise forms.ValidationError("There already exists reservation for those hours")
                if end_hour > reservation.start_hour and end_hour < reservation.end_hour:
                    raise forms.ValidationError("There already exists reservation for those hours")
                if start_hour <= reservation.start_hour and end_hour >= reservation.end_hour:
                    raise forms.ValidationError("There already exists reservation for those hours")

        return cleaned_data
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['autocomplete'] = 'off'

    