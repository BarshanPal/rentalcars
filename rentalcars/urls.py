from django.contrib import admin
from django.urls import path
from booking.views import BookingView
from home.views import Register
from home.views import Login

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/register/', Register.as_view(), name='register'),
    path('api/login/', Login.as_view(), name='login'),
    path('api/booking/', BookingView.as_view(), name='booking'),
]