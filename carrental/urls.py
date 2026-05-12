from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard_admin, name='dashboard_admin'),
    path('accounts/', include('accounts.urls')),
    path('voitures/', include('cars.urls')),
    path('reservations/', include('reservations.urls')),
    path('paiement/', include('payments.urls')),
    path('chatbot/', views.chatbot_api, name='chatbot_api'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
