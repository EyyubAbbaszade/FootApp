
from django.contrib import admin
from django.urls import path, include

from footapp.league.models import League

urlpatterns = [
    path('admin/', admin.site.urls),
    path('/api/v1', include('league.urls')),
]
