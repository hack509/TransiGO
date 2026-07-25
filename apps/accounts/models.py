from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """TransiGo's user model — one table for customers, drivers and staff.

    Auth flows (registration, driver onboarding...) are built in a later
    phase; this model exists now because AUTH_USER_MODEL cannot be swapped
    once migrations exist for the built-in one.
    """

    class Role(models.TextChoices):
        CUSTOMER = 'customer', 'Client'
        DRIVER = 'driver', 'Chauffeur'
        ADMIN = 'admin', 'Administrateur'

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CUSTOMER)
    phone_number = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return self.get_full_name() or self.username
