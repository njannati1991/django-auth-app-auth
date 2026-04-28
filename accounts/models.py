from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    
    mobile = models.CharField(max_length=11, unique=True)
    email = models.EmailField(unique=True)

    birth_date = models.DateField(null=True, blank=True)
    national_code = models.CharField(max_length=10, unique=True, null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    mobile_verified = models.BooleanField(default=False)


    def __str__(self):
        return self.username
    

class UserAvatar(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='avatar')
    image = models.ImageField(upload_to='avatars/')

    is_active = models.BooleanField(default=True)


    def __str__(self):
        return f"{self.user.username}'s Avatar"
