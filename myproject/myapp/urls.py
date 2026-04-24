from django.urls import path,include

from rest_framework.routers import DefaultRouter

from .views import CourseListCreateView

router = DefaultRouter()


urlpatterns=[
    path('courses/',CourseListCreateView.as_view(),name='courses'),
]