from django.urls import path, re_path
from api.views import UrlViewSet, redirect_short_url
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'shorten', UrlViewSet, basename='url')
urlpatterns = router.urls

urlpatterns += [
    re_path(r'^(?P<shortCode>[A-Za-z0-9]{5,15})/$', redirect_short_url, name='redirect_short_url'),
]