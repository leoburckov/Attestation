from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Electronics Network API",
        default_version='v1',
        description="API для управления сетью по продаже электроники",
        contact=openapi.Contact(email="admin@example.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('network.urls')),
    path('api-auth/', include('rest_framework.urls')),
    
    # Swagger documentation
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Простая функция для главной страницы
def home(request):
    html = """
    <html>
        <head>
            <title>Electronics Network API</title>
            <style>
                body { font-family: Arial; margin: 40px; line-height: 1.6; }
                h1 { color: #333; }
                ul { list-style-type: none; padding: 0; }
                li { margin: 10px 0; }
                a { color: #0066cc; text-decoration: none; }
                a:hover { text-decoration: underline; }
            </style>
        </head>
        <body>
            <h1>Electronics Network API</h1>
            <p>Добро пожаловать в API платформы торговой сети электроники!</p>
            <h2>Доступные ресурсы:</h2>
            <ul>
                <li> <a href="/admin/">Админ-панель</a></li>
                <li> <a href="/api/nodes/">Звенья сети (API)</a></li>
                <li> <a href="/api/products/">Продукты (API)</a></li>
                <li> <a href="/api/contacts/">Контакты (API)</a></li>
                <li> <a href="/swagger/">Swagger документация</a></li>
                <li> <a href="/redoc/">ReDoc документация</a></li>
            </ul>
        </body>
    </html>
    """
    return HttpResponse(html)

schema_view = get_schema_view(
    openapi.Info(
        title="Electronics Network API",
        default_version='v1',
        description="API для управления сетью по продаже электроники",
        contact=openapi.Contact(email="admin@example.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('', home, name='home'),  # Добавлена главная страница
    path('admin/', admin.site.urls),
    path('api/', include('network.urls')),
    path('api-auth/', include('rest_framework.urls')),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]