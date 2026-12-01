
from rest_framework import serializers

from enrollment_management.models import Enrollment

from course_management.models import Course
from course_management.serializers import CourseSerializer

class EnrollmentSerializer(serializers.ModelSerializer):

    student=serializers.StringRelatedField(read_only=True) #to display name of the student(field already present in Enrollment model)
    course=serializers.SerializerMethodField(read_only=True)# to display courses
    class Meta:

        model=Enrollment
        fields='__all__'
        read_only_fields=["id","student","course","enrolled_at","completed_at"]

    def get_course(self,obj):
        course_obj=Course.objects.get(id=obj.course.id)
        serializer_instance=CourseSerializer(course_obj)

        return serializer_instance.data