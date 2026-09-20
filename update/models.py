from django.db import models

class Profile(models.Model):
    Name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    phone_no = models.CharField(max_length=20)
    address = models.CharField(max_length=50)
    profile_pic = models.ImageField(upload_to='profile_pics/', blank=True, null=True)

    def __str__(self):
        return self.Name
