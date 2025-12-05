import random, string
from rest_framework import serializers
from .models import Url

def generate_code(length=10):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

class UrlSerializer(serializers.ModelSerializer):
    class Meta:
        model = Url
        fields = ['id', 'url', 'shortCode', 'createdAt', 'updatedAt']
        read_only_fields = ('shortCode', 'createdAt', 'updatedAt', 'accessCount')
    
    def create(self, validated_data):
        code = generate_code()
        while Url.objects.filter(shortCode=code).exists():
            code = generate_code()

        validated_data["shortCode"] = code
        return super().create(validated_data)

class UrlStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Url
        fields = '__all__'