from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import LessonListCreateAPIView

urlpatterns = [
    path('api/v1/auth/jwt/create/', TokenObtainPairView.as_view(), name='jwt_create'),
    path('api/v1/auth/jwt/refresh/', TokenRefreshView.as_view(), name='jwt_refresh'),
    path('api/v1/lessons/', LessonListCreateAPIView.as_view(), name='lessons_list_create'),
    path('api/v1/auth/google/', GoogleAuthAPIView.as_view(), name='google_auth'),
]