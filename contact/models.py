from django.db import models



# class contacten(models.Model):
#     first_name = models.CharField(max_length=50)
#     last_name = models.CharField(max_length=50)
#     email = models.EmailField()
#     mobile_number = models.CharField(max_length=15)
#     message = models.TextField()


# models.py
from django.db import models

class Contact(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    mobile_number = models.CharField(max_length=15)
    message = models.TextField()

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

  


# Create your models here.
