from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.db import models

UserModel = get_user_model()

class MultiFieldLoginBackend(ModelBackend):
    
    def authenticate(self, request, username = None, password = None, **kwargs):
        try:
            user = UserModel.objects.get(
                models.Q(username=username) |
                models.Q(email=username) |
                models.Q(mobile=username)
            )
        except UserModel.DoesNotExist:
            return None
        
        if user.check_password(password):
            return user
                
        return None