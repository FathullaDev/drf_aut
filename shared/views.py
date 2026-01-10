from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from users.models import *
from users.serializers import *
from rest_framework import permissions

class SignUpView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = SignUpSerializer
    permission_classes = (permissions.AllowAny,)