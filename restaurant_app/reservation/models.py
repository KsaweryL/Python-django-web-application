from django.db import models

# Create your models here.

class Table(models.Model):
    name = models.CharField(max_length=100)
    size = models.IntegerField()

    def __str__(self):
        return self.name


class Reservation(models.Model):
    table = models.ForeignKey(Table, on_delete=models.SET_DEFAULT, default=1)
    start_hour = models.IntegerField()
    end_hour = models.IntegerField()
    client_name = models.CharField(max_length=100)
    client_phone = models.CharField(max_length=100)
    date = models.DateField()