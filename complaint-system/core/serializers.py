from django.contrib.auth.hashers import make_password
from rest_framework import serializers

from .models import Userinfo, Category, Contactus, ComplaintRegister


class UserinfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Userinfo
        fields = [
            'id',
            'name',
            'email',
            'contact',
            'address',
            'status',
            'created_at',
            'updated_at',
            'password',
        ]
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def create(self, validated_data):
        password = validated_data.get('password')
        if password:
            validated_data['password'] = make_password(password)
        return super().create(validated_data)


class UserProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Userinfo
        fields = ['name', 'contact', 'address', 'password']
        extra_kwargs = {
            'password': {'write_only': True, 'required': False},
        }

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.password = make_password(password)
        instance.save()
        return instance


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'cname']


class ContactusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contactus
        fields = ['id', 'name', 'email', 'phone', 'message', 'status', 'created_at']


class ComplaintRegisterSerializer(serializers.ModelSerializer):
    user_name = serializers.ReadOnlyField(source='user.name')
    category_name = serializers.ReadOnlyField(source='category.cname')

    class Meta:
        model = ComplaintRegister
        fields = [
            'id',
            'user',
            'category',
            'message',
            'status',
            'admin_note',
            'created_at',
            'user_name',
            'category_name',
        ]
