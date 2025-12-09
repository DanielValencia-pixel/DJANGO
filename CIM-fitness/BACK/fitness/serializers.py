from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, WeeklyProgress


class RegisterSerializer(serializers.ModelSerializer):
    age = serializers.IntegerField(write_only=True)
    height_cm = serializers.FloatField(write_only=True)
    weight_kg = serializers.FloatField(write_only=True)
    goal = serializers.CharField(write_only=True)
    level = serializers.CharField(write_only=True)
    workout_days_per_week = serializers.IntegerField(write_only=True)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
            'age',
            'height_cm',
            'weight_kg',
            'goal',
            'level',
            'workout_days_per_week',
        ]
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        age = validated_data.pop('age')
        height_cm = validated_data.pop('height_cm')
        weight_kg = validated_data.pop('weight_kg')
        goal = validated_data.pop('goal')
        level = validated_data.pop('level')
        workout_days_per_week = validated_data.pop('workout_days_per_week')

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
        )

        UserProfile.objects.create(
            user=user,
            age=age,
            height_cm=height_cm,
            weight_kg=weight_kg,
            goal=goal,
            level=level,
            workout_days_per_week=workout_days_per_week,
        )

        return user


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = [
            'age',
            'height_cm',
            'weight_kg',
            'goal',
            'level',
            'workout_days_per_week',
        ]


class WeeklyProgressSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = WeeklyProgress
        fields = [
            'id',
            'week_start',
            'weight_kg',
            'gym_days',
            'diet_days',
            'note',
            'created_at',
        ]
