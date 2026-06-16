from django.contrib import admin
from django.urls import path, include, re_path
from . import views
from django.conf.urls.static import static
from django.conf import settings
from django.views.static import serve

urlpatterns = [
	re_path(r'^media/(?<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
	re_path(r'^tatic/(?<path>.*)$', serve, {'document_root': settings.STATIC_ROOT}),
    path('admin/', admin.site.urls),
    path('', views.home),
    path('about/', views.about),
	path('posts/', include('posts.urls')),
	path('users/', include('users.urls'))
]

# urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
