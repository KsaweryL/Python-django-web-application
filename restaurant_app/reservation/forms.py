from django import forms
from .models import Reservation, Table


class TableForm(forms.ModelForm):
    class Meta:
        model = Table  # Specify the model the form is based on
        fields = ['name', 'size']  # Specify which fields to include in the form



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
        reservations = Reservation.objects.all().filter(date=self.cleaned_data.get('date'))
        reservations.filter(table = self.cleaned_data.get('table'))

        for reservation in reservations:
            for i in range(end_hour-start_hour):
                if  i + start_hour > reservation.start_hour and i + start_hour < reservation.end_hour:
                    raise forms.ValidationError("There already exists reservation for those hours")
            

        return cleaned_data