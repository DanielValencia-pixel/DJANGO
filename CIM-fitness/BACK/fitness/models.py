from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    GOAL_CHOICES = [
        ('lose_fat', 'Lose fat'),
        ('gain_muscle', 'Gain muscle'),
        ('maintain', 'Maintain weight'),
    ]
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField() 
    height_cm = models.FloatField()
    weight_kg = models.FloatField()
    goal = models.CharField(max_length=20, choices=GOAL_CHOICES)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    workout_days_per_week = models.IntegerField(default=3)

    def __str__(self):
        return self.user.username


class WorkoutPlan(models.Model):
    goal = models.CharField(max_length=20, choices=UserProfile.GOAL_CHOICES)
    level = models.CharField(max_length=20, choices=UserProfile.LEVEL_CHOICES)
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return f"{self.name} ({self.goal} - {self.level})"


class DietPlan(models.Model):
    goal = models.CharField(max_length=20, choices=UserProfile.GOAL_CHOICES)
    level = models.CharField(max_length=20, choices=UserProfile.LEVEL_CHOICES)
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return f"{self.name} ({self.goal} - {self.level})"


class WeeklyProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    week_start = models.DateField()
    weight_kg = models.FloatField(null=True, blank=True)
    gym_days = models.IntegerField()
    diet_days = models.IntegerField()
    note = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.week_start}"