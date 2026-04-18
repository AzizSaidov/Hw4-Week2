from rest_framework import serializers
from django.contrib.auth import get_user_model

from .models import Course, Lesson

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'password', 'role')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            role=validated_data.get('role', 'STUDENT')
        )
        return user





class CourseSerializer(serializers.ModelSerializer):
    teacher_name = serializers.SerializerMethodField()
    lessons_count = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = ('id', 'title', 'description', 'teacher', 'teacher_name', 'lessons_count', 'created_at')

    def get_teacher_name(self, obj):
        return obj.teacher.username

    def get_lessons_count(self, obj):
        return obj.lessons.count()




class LessonSerializer(serializers.ModelSerializer):
    short_content = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = ('id', 'course', 'title', 'content', 'short_content', 'created_at')

    def get_short_content(self, obj):
        if len(obj.content) > 30:
            return obj.content[:30] + '...'
        return obj.content
    



