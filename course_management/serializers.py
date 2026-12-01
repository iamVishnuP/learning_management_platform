from rest_framework import serializers
from django.db.models import Sum

from course_management.models import Course

from module_management.models import Module
from module_management.serializers import ModuleSerializer
from lesson_management.models import Lesson
from review_management.models import Review
from review_management.serializers import ReviewSerializer

class CourseSerializer(serializers.ModelSerializer):

    module_count= serializers.SerializerMethodField(read_only=True) # this is not present in course model,
                                                                    # but we need to display when courses is listed
                                                                    # defined in   get_module_count

    module= serializers.SerializerMethodField(read_only=True) # to add a field which is not present in course model

    course_duration=serializers.SerializerMethodField(read_only=True)

    course_review=serializers.SerializerMethodField(read_only=True)

    class Meta:
         model=Course
         fields='__all__'
         read_only_fields=["id","trainer","slug","created_at","updated_at"]

    def get_module_count(self,obj):

         return Module.objects.filter(course=obj).count()

    def get_module(self,obj):  # This fn returns only PYNT

         qs= Module.objects.filter(course=obj) # obj refers to Course Model

         serializer_instance=ModuleSerializer(qs,many=True)

         return serializer_instance.data

    def get_course_duration(self,obj):

        return Lesson.objects.filter(module__course=obj).values("duration").aggregate(total=Sum("duration")).get("total",0)
           
           # module__course --> goes to Lesson model, take the Module model and go to Module model
           # and take tha Course model and match it with obj(Course)

   
    def  get_course_review(self,obj):

         qs= Review.objects.filter(course=obj)
         serializer_instance=ReviewSerializer(qs,many=True)
         return serializer_instance.data
         