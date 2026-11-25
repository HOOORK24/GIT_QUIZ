from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from quiz.views import page_not_found

handler404 = page_not_found
admin.site.site_header = "Панель администрирования Quiz-сервиса"
admin.site.index_title = "Управление тестами и категориями"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('quiz.urls')),
    path('users/', include('users.urls', namespace="users")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)