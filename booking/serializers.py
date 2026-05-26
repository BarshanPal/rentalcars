from rest_framework import serializers
from .models import Booking
from home.models import UserProfile, Vehicle


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'user', 'role', 'phone']


class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = [
            'id',
            'title',
            'description',
            'city',
            'location',
            'pickup_location',
            'vehicle_type',
            'make',
            'model',
            'transmission',
            'hourly_rate',
            'daily_rate',
            'weekly_rate',
            'is_active'
        ]


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

    def validate(self, data):

        start_time = data.get('start_time')
        end_time = data.get('end_time')

        if start_time >= end_time:
            raise serializers.ValidationError(
                "End time must be after start time"
            )

        return data


class BookingDetailSerializer(serializers.ModelSerializer):

    user = UserProfileSerializer(read_only=True)
    vehicle = VehicleSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = '__all__'