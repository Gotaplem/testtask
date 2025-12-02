from django.contrib import admin
from django.urls import include, path, re_path
from django.contrib.auth import views as auth_views
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Основные пути проекта
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),  # ваша API логика
    path('login-page/', auth_views.LoginView.as_view(
        template_name='registration/login.html',
        redirect_authenticated_user=True,
        next_page='/api/events/'
    ), name='login_page'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

# DRF-YASG схема
schema_view = get_schema_view(
   openapi.Info(
      title="TestTask API",
      default_version='v1',
      description="Документация API",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

# Swagger UI и JSON/YAML схемы
urlpatterns += [
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
]
