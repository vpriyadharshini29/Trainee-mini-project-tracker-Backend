from rest_framework import serializers
from .models import Project

# Serializer converts model instances to JSON and validates input
class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id','title','description','assignedTo','priority','dueDate','status','createdAt']
