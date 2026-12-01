from django.shortcuts import render,get_object_or_404

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import permissions,authentication

from course_management.models import Course

from review_management.models import Review
from review_management.serializers import ReviewSerializer

# Create your views here.

class ReviewListView(ListAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ReviewSerializer

    def get_queryset(self):
        return Review.objects.filter(student=self.request.user)

class ReviewCreateView(CreateAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ReviewSerializer

    def perform_create(self, serializer):

        course_id=self.kwargs.get("pk")
        course_obj= get_object_or_404(Course,id=course_id)
        
        return  serializer.save(course=course_obj,student=self.request.user)

class ReviewRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ReviewSerializer

    def get_object(self):
        return Review.objects.get(student=self.request.user)
    
