from django.db import models
from django.contrib.auth.models import AbstractBaseUser , BaseUserManager , PermissionsMixin


# Ceate your models here.
class UserManager(BaseUserManager):
    def create_user(self , email , password , **other_fields):
        if not email:
            raise ValueError('Need Email!')
        email = self.normalize_email(email)
        user = self.model(email = email , **other_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self , email , password , **other_fields):
        other_fields.setdefault('is_staff', True)
        other_fields.setdefault('is_superuser', True)
        return self.create_user(email , password , **other_fields)

class User(AbstractBaseUser , PermissionsMixin):
    email = models.EmailField(unique=True) # فريد وممنوع التكرار
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    objects=UserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return f"{self.first_name} - {self.last_name}" 
