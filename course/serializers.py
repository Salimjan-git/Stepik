from rest_framework import serializers
from .models import Course, Enrollment
from accounts.serializers import CustomUserSerializer

class CourseSerializer(serializers.ModelSerializer):
    instructor = CustomUserSerializer(read_only=True)
    
    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'instructor', 'price', 'created_at', 'updated_at']

class EnrollmentSerializer(serializers.ModelSerializer):
    student = CustomUserSerializer(read_only=True)
    course = CourseSerializer(read_only=True)
    
    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'course', 'enrolled_at']