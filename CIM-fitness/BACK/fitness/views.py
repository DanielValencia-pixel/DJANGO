from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import (
    RegisterSerializer,
    WeeklyProgressSerializer,
    UserProfileSerializer,
)
from .models import WeeklyProgress, UserProfile


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class MeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        profile = UserProfile.objects.get(user=request.user)

        data = {
            "id": request.user.id,
            "username": request.user.username,
            "email": request.user.email,
            "age": profile.age,
            "height_cm": profile.height_cm,
            "weight_kg": profile.weight_kg,
            "goal": profile.goal,
            "level": profile.level,
            "workout_days_per_week": profile.workout_days_per_week,
        }
        return Response(data)


class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return UserProfile.objects.get(user=self.request.user)


class WeeklyProgressView(generics.ListCreateAPIView):
    serializer_class = WeeklyProgressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return WeeklyProgress.objects.filter(
            user=self.request.user
        ).order_by('-week_start')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class WeeklyProgressDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WeeklyProgressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return WeeklyProgress.objects.filter(user=self.request.user)
