from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('laboratorios.urls')),  # substitua 'usuarios' pelo nome do seu app
]
