from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Booking(BaseModel):

    vehicle = models.ForeignKey(
        'home.Vehicle',
        on_delete=models.CASCADE,
    )

    user = models.ForeignKey(
        'home.UserProfile',
        on_delete=models.CASCADE,
    )

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    start_time = models.DateTimeField()

    end_time = models.DateTimeField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('confirmed', 'Confirmed'),
            ('cancelled', 'Cancelled')
        ],
        default='pending'
    )

    def __str__(self):
        return f"{self.user} - {self.vehicle}"