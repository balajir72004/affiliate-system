from django.contrib import admin
from django.urls import path, include   # 👈 include is IMPORTANT

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),   # 👈 THIS LINE FIXES YOUR ERROR
]
