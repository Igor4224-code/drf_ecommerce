from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password

from .models import User


class CreateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('email', 'password')
        extra_kwargs = {'password': {'write_only': True}}

    def validate_password(self, value: str) -> str:
        # Проверка сложности пароля через стандартные валидаторы Django
        validate_password(value)
        return value

    def create(self, validated_data: dict) -> User:
        # Создаём пользователя и хешируем пароль через set_password
        user = User(email=validated_data['email'])
        user.set_password(validated_data['password'])
        user.save()
        return user
