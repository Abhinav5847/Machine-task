from rest_framework import serializers
from .models import User,Courses,Subscription,Lession


class CourseSerializer(serializers.Serializer):
    class Meta:
        model = Courses
        fields = '__all__'

class SubscriptionSerializer(serializers.Serializer):
    class Meta:
        model = Subscription
        fields = [' is_paid']

class LessionSerializer(serializers.Serializer):
    class Meta:
        model = Lession
        fields = ['is_completed']        











                
