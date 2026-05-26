from django.db import models
from .constants import Role_choice
from .constants import Car_type
from .constants import Transmission_type


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class UserProfile(models.Model):
    user = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)
    role = models.CharField(max_length=20, choices=Role_choice.CHOICES)
    phone = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)

    def __str__(self):
      return self.user.username
    
class Vehicle(BaseModel):

    owner = models.ForeignKey(
        UserProfile,
        on_delete=models.CASCADE,
    )

    title = models.CharField(max_length=100)

    description = models.TextField()

    city = models.CharField(max_length=50)

    location = models.CharField(max_length=100)

    pickup_location = models.CharField(max_length=100)

    vehicle_type = models.CharField(
        max_length=50,
        choices=Car_type.CHOICES
    )

    make = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    model = models.CharField(max_length=50)

    transmission = models.CharField(
        max_length=20,
        choices=Transmission_type.CHOICES
    )

    hourly_rate = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    daily_rate = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    weekly_rate = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    is_active = models.BooleanField(default=True)


class VehicleImage(BaseModel):

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='vehicle_images/'
    )

