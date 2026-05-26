from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from home.serializer import RegisterSerializer
from home.serializer import LoginSerializer


class Register(APIView):

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        userprofile = serializer.save()   # save only once

        # IMPORTANT: token must be created using Django User
        token, _ = Token.objects.get_or_create(user=userprofile.user)

        return Response({
            "token": token.key,
            "user": userprofile.user.username,
            "message": "User registered successfully"
        })


class Login(APIView):

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']

        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            "token": token.key,
            "message": "User logged in successfully"
        })
