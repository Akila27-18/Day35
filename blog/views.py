from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Blog
from .serializers import BlogV1Serializer, BlogV2Serializer


class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()

    def get_serializer_class(self):
        if self.request.version == "v2":
            return BlogV2Serializer
        return BlogV1Serializer

    def perform_create(self, serializer):
        # Automatically set logged-in user as author
        serializer.save(author=self.request.user)


    # Extra action to increase view count in v2
    @action(detail=True, methods=["post"], url_path="increment-view")
    def increment_view(self, request, pk=None):
        blog = self.get_object()
        blog.view_count += 1
        blog.save()
        return Response({"view_count": blog.view_count})
