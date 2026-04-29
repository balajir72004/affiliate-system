from django.contrib.auth.models import User
from rest_framework import serializers
from .models import AffiliateProfile


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        # Create user
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        # Create affiliate profile automatically
        AffiliateProfile.objects.create(user=user)

        return user