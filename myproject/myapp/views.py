from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse
import json





from .models import Courses,Subscription,Students,Lession
from .serializers import CourseSerializer,SubscriptionSerializer,LessionSerializer



class CourseListCreateView(APIView):
    def post(self,request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid:
            return Response(serializer.data,status=status.HTTP_200_OK)
        
    def get(self,request):
        courses = Courses.objects.filter(category=request.data,manu=True)
        serializer = CourseSerializer(courses)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
class SubscriptionDetails(APIView):
    def post(self,request):
        user = Students.objects.get(id=request.user.id)
        serializer = SubscriptionSerializer(user)

        if serializer.is_valid():
            user.is_paid = True
            return Response({"message":"payment successfull"},status=status.HTTP_200_OK)

    def get(self,request,id):
        user = Students.objects.get(id=id)
        if user.is_paid == True:
            return Response({"status":"Paid"})
        else:
            return Response({"status":"not paid"})  
        
# class LessionCreate(APIView):
#     def post(self,request):
#         serializer = LessionSerializer(data=request.data)
#         if serializer.is_valid():

        

    





