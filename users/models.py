from django.db import models

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils import timezone


class UserProfileManager(BaseUserManager):

    def create_user(self, email, user_name, first_name, password=None, **other_fields):
        """ Create a new user profile """
        if not email:
            raise ValueError('User must have an email address')

        email = self.normalize_email(email)
        user = self.model(email=email, user_name=user_name, first_name=first_name, **other_fields)

        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_superuser(self, email, user_name, first_name, password=None, **other_fields):
        """ Create a new superuser profile """

        other_fields.setdefault("is_staff", True)
        other_fields.setdefault("is_superuser", True)
        other_fields.setdefault("is_active", True)

        if other_fields.get("is_staff") is not True:
            raise ValueError("is_staff must be set to True when creating a superuser")
        
        if other_fields.get("is_superuser") is not True:
            raise ValueError("is_superuser must be set to True when creating a superuser")

        return self.create_user(email, user_name, first_name, password, **other_fields)
    


# Create your models here.
class UserProfile(AbstractBaseUser, PermissionsMixin):
    """ Database model for users in the system """
    email = models.EmailField(max_length=255, unique=True)
    user_name = models.CharField(max_length=150, unique=True)
    first_name = models.CharField(max_length=150, blank=True)

    start_date = models.DateTimeField(default=timezone.now)

    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)

    objects = UserProfileManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['user_name', 'first_name']

    def __str__(self):
        """ Return string representation of our user """
        return self.email
