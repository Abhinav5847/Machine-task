from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.


# Task: Build a Subscription-Based Course Platform API
# Time: 90 minutes
# Problem Statement:
# Build a course subscription platform backend (Django + DRF):

# Core Features:
# POST /courses: Create course (only instructors)
# GET /courses: List courses (with filtering by category)
# POST /subscriptions: Student subscribe to course (payment via Razorpay)
# GET /subscriptions/:id: Get subscription status
# POST /progress: Mark lesson as completed
# GET /certificates: Generate certificate when course is 100% complete

# Key Requirements:
# Authentication: JWT (student, instructor, admin roles)
# Authorization: Student can only see courses they're subscribed to
# Pagination: List 10 courses per page
# Filtering: Filter by category, price range
# Transaction Safety: Duplicate subscription shouldn't charge twice
# Async Email: Send certificate as PDF email when completed (use Celery or background task)
# Query Optimization: Don't have N+1 queries

# Database Design:
# User model (with roles)
# Course model
# Subscription model
# Lesson model
# Progress model
# Certificate model

# Testing:
# Write at least 3 unit tests (JWT auth, duplicate subscription, permission check)


class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')

class Courses(models.Model):
    name = models.CharField(max_length=55)
    price = models.IntegerField()
    category = models.CharField()

    def __str__(self):
        return self.name

class Lession(models.Model):
    course = models.ForeignKey(Courses,on_delete=models.CASCADE,related_name='lessions')
    title = models.CharField(max_length=255)
    content = models.TextField()
    order = models.PositiveIntegerField()


class Progress(models.Model):
    student = models.ForeignKey(User,on_delete=models.CASCADE)
    course = models.ForeignKey(Courses,on_delete=models.CASCADE)
    is_completed = models.BooleanField(default=False)
    updated_at = models.DateField(auto_now_add=True)



class Students(models.Model):
    name = models.CharField()
    age = models.IntegerField()
    course = models.ForeignKey(Courses,on_delete=models.CASCADE) 

    def __str__(self):
        return self.name  

class Subscription(models.Model):
    student = models.ForeignKey(User,related_name='subs',on_delete=models.CASCADE)
    course = models.ForeignKey(Courses,on_delete=models.CASCADE)
    is_paid = models.BooleanField(default=False)

    class Meta:
        # Prevent double subscriptions/charging
        unique_together = ('student', 'course')





        



    



