from django.contrib import admin
from django.urls import path
from calculator import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_view, name='home'),        # главная страница
    path('omlet/', views.omlet_view, name='omlet'),
    path('pasta/', views.pasta_view, name='pasta'),
    path('buter/', views.buter_view, name='buter'),
]