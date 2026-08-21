from rest_framework import serializers

class GoogleAuthSerializer(serializers.Serializer):
    code = serializers.CharField(required=True, write_only=True)