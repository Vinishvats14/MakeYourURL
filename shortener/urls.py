from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('create/', views.create_link, name='create_link'),
    path('api/links/', views.LinkCreateAPIView.as_view(), name='api_create_link'),
    path('<str:short_code>/', views.redirect_view, name='redirect'),
]
