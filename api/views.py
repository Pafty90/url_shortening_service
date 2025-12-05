from django.shortcuts import get_object_or_404, redirect
from django.db.models import F
from .models import Url
from .serializers import UrlSerializer, UrlStatsSerializer
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

# Create your views here.
class UrlViewSet(viewsets.ModelViewSet):
    serializer_class = UrlSerializer
    queryset = Url.objects.all()
    lookup_field = "shortCode"

    @action(detail=True, methods=['get'])
    def stats(self, request, shortCode=None):
        url_obj = self.get_object()
        serializer = UrlStatsSerializer(url_obj)
        return Response(serializer.data)

def redirect_short_url(request, shortCode):
    url_obj = get_object_or_404(Url, shortCode=shortCode)

    Url.objects.filter(id=url_obj.id).update(accessCount=F('accessCount') + 1)

    return redirect(url_obj.url)