from rest_framework import serializers
from home.models import UserProfile, Vehicle
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate

class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserProfile
        fields = '__all__'

    def validate_user(self, value):
        if UserProfile.objects.filter(user=value).exists():
            raise serializers.ValidationError("Username already exists")
        return value

    def validate_phone(self, value):
        if UserProfile.objects.filter(phone=value).exists():
            raise serializers.ValidationError("Phone number already exists")
        return value

    def create(self, validated_data):
        role = validated_data.get('role')
        phone = validated_data.get('phone')
        password = validated_data.get('password')
        user_field = validated_data.get('user')

        # If user is FK to Django User, user_field is username or id depending on your model
        user = User.objects.create_user(
            username=user_field,
            password=password
        )

        userprofile = UserProfile.objects.create(
            user=user,
            role=role,
            phone=phone
        )
        

        token, _ = Token.objects.get_or_create(user=user)

        return userprofile
    


class LoginSerializer(serializers.Serializer):
    user = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        user=authenticate(username=data['user'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Invalid credentials")
        return {"user": user}
    


class carserializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = '__all__'

        def validate(self, data):
            if data['hourly_rate'] < 0:
                raise serializers.ValidationError("Hourly rate must be non-negative")
            if data['daily_rate'] < 0:
                raise serializers.ValidationError("Daily rate must be non-negative")
            if data['weekly_rate'] < 0:
                raise serializers.ValidationError("Weekly rate must be non-negative")
            if data['location'] == "":
                raise serializers.ValidationError("Location cannot be empty")
            if data['pickup_location'] == "":
                raise serializers.ValidationError("Pickup location cannot be empty")
            if data['location'] == data['pickup_location']:
                raise serializers.ValidationError("Location and pickup location cannot be the same")
            return data