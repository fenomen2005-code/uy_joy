

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Uy-joy boshqaruvi"
admin.site.site_title = "Uy-joy admin"
admin.site.index_title = "E'lonlarni boshqarish"

urlpatterns = [
    path('boshqaruv-7x9k/', admin.site.urls),   # maxfiy manzil, o'zingiz eslab qoling
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', include('elonlar.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)