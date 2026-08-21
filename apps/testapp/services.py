import requests
from django.conf import settings
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User


def authenticate_google_user(code: str) -> dict:
    token_url = 'https://oauth2.googleapis.com/token'
    token_data = {
        'code': code,
        'client_id': getattr(settings, 'GOOGLE_CLIENT_ID', ''),
        'client_secret': getattr(settings, 'GOOGLE_CLIENT_SECRET', ''),
        'redirect_uri': getattr(settings, 'GOOGLE_REDIRECT_URI', ''),
        'grant_type': 'authorization_code',
    }

    token_response = requests.post(token_url, data=token_data)
    token_json = token_response.json

    if 'access_token' not in token_json:
        raise ValueError('Не удалось получить access_token от Google')

    google_access_token = token_json['access_token']

    userinfo_url = 'https://www.googleapis.com/oauth2/v2/userinfo'
    headers = {'Authorization': f'Bearer {google_access_token}'}
    userinfo_response = requests.get(userinfo_url, headers=headers)
    userinfo = userinfo_response.json()

    email = userinfo.get('email')
    if not email:
        raise ValueError('Email не предоставлен сервисом Google')

    user, created = User.objects.get_or_create(
        email=email,
        defaults={'role': User.Role.STUDENT},
    )

    refresh = RefreshToken.for_user(user)

    return {
        'access': str(refresh.access_token),
        'refresh': str(refresh),
        'is_new_user': created,
        'user': {
            'id': user.id,
            'email': user.email,
            'role': user.role,
        },
     }