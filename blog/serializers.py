from rest_framework import serializers
from .models import Blog

# v1 serializer (basic CRUD)
class BlogV1Serializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ["id", "title", "content"]

# v2 serializer (adds category, tags, view_count)
class BlogV2Serializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ["id", "title", "content", "category", "tags", "view_count"]
        read_only_fields = ["view_count"]
