from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import check_password
from datetime import timedelta
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework.permissions import AllowAny

from .models import Userinfo, Category, Contactus, ComplaintRegister
from .serializers import (
    UserinfoSerializer,
    UserProfileUpdateSerializer,
    CategorySerializer,
    ContactusSerializer,
    ComplaintRegisterSerializer,
)


class RegisterAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        contact = request.data.get('contact')

        if email and Userinfo.objects.filter(email=email).exists():
            return Response({'detail': 'Email already registered'}, status=status.HTTP_400_BAD_REQUEST)
        if contact and Userinfo.objects.filter(contact=contact).exists():
            return Response({'detail': 'Contact already registered'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = UserinfoSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({'message': 'Registered successfully', 'data': UserinfoSerializer(user).data},
                            status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({'detail': 'Email and password are required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = Userinfo.objects.get(email=email)
        except Userinfo.DoesNotExist:
            return Response({'detail': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        if user.status != 'Active':
            return Response({'detail': 'User is not active'}, status=status.HTTP_403_FORBIDDEN)

        if not check_password(password, user.password):
            return Response({'detail': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        token = AccessToken.for_user(user)
        token.set_exp(lifetime=timedelta(hours=24))
        token['email'] = user.email

        return Response({'token': str(token), 'user': UserinfoSerializer(user).data}, status=status.HTTP_200_OK)


class UserProfileAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        try:
            user = Userinfo.objects.get(pk=pk)
        except Userinfo.DoesNotExist:
            return Response({'detail': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
        return Response(UserinfoSerializer(user).data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        try:
            user = Userinfo.objects.get(pk=pk)
        except Userinfo.DoesNotExist:
            return Response({'detail': 'User not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = UserProfileUpdateSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(UserinfoSerializer(user).data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CategoryListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        categories = Category.objects.order_by('id')
        return Response(CategorySerializer(categories, many=True).data, status=status.HTTP_200_OK)


class ContactusCreateAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ContactusSerializer(data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(ContactusSerializer(obj).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ComplaintCreateAPIView(APIView):
    def post(self, request):
        serializer = ComplaintRegisterSerializer(data=request.data)
        if serializer.is_valid():
            obj = serializer.save()
            return Response(ComplaintRegisterSerializer(obj).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserComplaintListAPIView(APIView):
    def get(self, request, user_id):
        complaints = ComplaintRegister.objects.filter(user_id=user_id).order_by('-created_at')
        return Response(ComplaintRegisterSerializer(complaints, many=True).data, status=status.HTTP_200_OK)
