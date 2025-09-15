from rest_framework import viewsets, generics, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from .models import Project
from .serializers import ProjectSerializer
from .permissions import IsTrainerOrOwner
from django.contrib.auth.models import User
from rest_framework.views import APIView

# MeView returns basic user info after login so frontend can know role
class MeView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        user = request.user
        return Response({'username': user.username, 'role': 'trainer' if user.is_staff else 'trainee', 'email': user.email})

# ViewSet provides list/create/retrieve/update/delete
class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all().order_by('-createdAt')
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsTrainerOrOwner]

    def get_queryset(self):
        qs = super().get_queryset()
        status = self.request.query_params.get('status')
        priority = self.request.query_params.get('priority')
        dueDate = self.request.query_params.get('dueDate')
        if status:
            qs = qs.filter(status=status)
        if priority:
            qs = qs.filter(priority=priority)
        if dueDate:
            qs = qs.filter(dueDate=dueDate)
        return qs
