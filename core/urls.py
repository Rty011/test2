from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from core.yasg import urlpatterns_yasg

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(urlpatterns_yasg)),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    # JWT авторизация
    path(
        'api/v1/auth/jwt/create/',
        TokenObtainPairView.as_view(),
        name='jwt_create',
    ),
    path(
        'api/v1/auth/jwt/refresh/',
        TokenRefreshView.as_view(),
        name='jwt_refresh',
    ),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL, document_root=settings.MEDIA_ROOT
    ) + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
else:
    urlpatterns += [
        re_path(
            r'^back_media/(?P<path>.*)$',
            serve,
            {'document_root': settings.MEDIA_ROOT},
        ),
    ]