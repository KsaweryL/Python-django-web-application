from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Role(models.Model):
    name = models.CharField(max_length=100)

class User_role(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_DEFAULT, default=1)
    role = models.ForeignKey(Role, on_delete=models.SET_DEFAULT, default=1)

