from django.shortcuts import render,get_object_or_404

from rest_framework.generics import ListAPIView,CreateAPIView,UpdateAPIView,DestroyAPIView,RetrieveAPIView
from rest_framework import permissions,authentication

from enrollment_management.serializers import EnrollmentSerializer
from enrollment_management.models import Enrollment

from course_management.models import Course
# Create your views here.

class EnrollmentListView(ListAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=EnrollmentSerializer

    def get_queryset(self):
        return Enrollment.objects.filter(student=self.request.user)

#seperate list and create view because create url contains course and its id (course/<int:pk>/enrollment/)
class EnrollmentCreateView(CreateAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=EnrollmentSerializer

    def perform_create(self, serializer):

        course_id=self.kwargs.get("pk")
        course_obj=get_object_or_404(Course,id=course_id)


        return serializer.save(student=self.request.user,course=course_obj)
    
