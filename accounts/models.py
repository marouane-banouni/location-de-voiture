from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    telephone = models.CharField(max_length=20, blank=True)
    is_agent = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"
