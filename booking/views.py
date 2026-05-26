from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from booking.models import Booking
from .serializers import BookingSerializer,BookingDetailSerializer
from home.models import UserProfile, Vehicle


# Create your views here.
class BookingView(APIView):

    def post(self, request):

        vehicle_id = request.data.get('vehicle_id')
        user_id = request.data.get('user')

        try:
            vehicle = Vehicle.objects.get(id=vehicle_id)

        except Vehicle.DoesNotExist:
            return Response(
                {"error": "Vehicle not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            user = UserProfile.objects.get(id=user_id)

        except UserProfile.DoesNotExist:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = BookingSerializer(data=request.data)

        if serializer.is_valid():

            start_time = serializer.validated_data['start_time']
            end_time = serializer.validated_data['end_time']

            # Check overlapping bookings
            overlapping_bookings = Booking.objects.filter(
                vehicle=vehicle,
                start_time__lt=end_time,
                end_time__gt=start_time,
                status='confirmed'
            )

            if overlapping_bookings.exists():

                return Response(
                    {"error": "Vehicle already booked for this time slot"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            duration = (end_time - start_time).days

            if duration == 0:
                duration = 1

            total_price = duration * vehicle.daily_rate

            serializer.save(
                user=user,
                vehicle=vehicle,
                total_price=total_price
            )

            return Response(
                {
                    "message": "Booking created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def get(self, request):

        bookings = Booking.objects.select_related(
            'user',
            'vehicle'
        ).all()

        serializer = BookingDetailSerializer(
            bookings,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )