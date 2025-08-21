from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BlogViewSet

router = DefaultRouter()
router.register("blogs", BlogViewSet, basename="blog")

urlpatterns = [
    path("v1/", include(router.urls)),
    path("v2/", include(router.urls)),
]
