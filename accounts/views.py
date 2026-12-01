from django.shortcuts import render,get_object_or_404

from accounts.serializers import TrainerSerializer,TrainerProfileSerializer,StudentSerializer,StudentProfileSerializer
from accounts.models import TrainerProfile,StudentProfile

from rest_framework.generics import CreateAPIView,UpdateAPIView,RetrieveAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions
# Create your views here.
class TrainerSignUpView(CreateAPIView):
    serializer_class=TrainerSerializer   #post 
    

class TrainerRetreiveUpdateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def get(self,request):

        auth_user=request.user
        qs= TrainerProfile.objects.get(user=auth_user)
        serializer_instance=TrainerProfileSerializer(qs)
        return Response(serializer_instance.data)

    def put(self,request):
        instance=TrainerProfile.objects.get(user=request.user)
        form_data=request.data
        serializer_insatnce=TrainerProfileSerializer(data=form_data,instance=instance)
        if serializer_insatnce.is_valid():
            serializer_insatnce.save()
            return Response(serializer_insatnce.data)
        else:
            return Response(serializer_insatnce.errors)




class StudentSignUpView(CreateAPIView):

    serializer_class= StudentSerializer 


class StudentRetreiveUpdateView(UpdateAPIView,RetrieveAPIView):
    serializer_class=StudentProfileSerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    

    def get_object(self):  # overriding this because we are not passing id, to get the user based on token
        return get_object_or_404(StudentProfile,user=self.request.user)
    