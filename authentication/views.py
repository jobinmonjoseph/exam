from django.shortcuts import render

# Create your views here.

from rest_framework import generics

from rest_framework.permissions import AllowAny

from . models import Profile

from . serializers import RegisterSerializer

class RegisterView(generics.CreateAPIView):

    queryset = Profile.objects.all()

    serializer_class = RegisterSerializer

    permission_classes = [AllowAny]
