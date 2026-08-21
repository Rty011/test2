from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .permissions import IsTeacherOrReadOnly
from .serializers import GoogleAuthSerializer
from .services import authenticate_google_user


class LessonListCreateAPIView(APIView):
    permission_classes = [IsTeacherOrReadOnly]

    def get(self, request):
        return Response({'message': 'Уроки'}, status=status.HTTP_200_OK)

    def post(self, request):
        return Response({'message': 'Урок создан'}, status=status.HTTP_201_CREATED)


class GoogleAuthAPIView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = GoogleAuthSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            data = authenticate_google_user(serializer.validated_data['code'])
            return Response(data, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception:
            return Response(
                {'detail': 'Ошибка при авторизации через Google'},
                status=status.HTTP_400_BAD_REQUEST,
            )