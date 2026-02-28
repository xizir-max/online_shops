from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='index'),
    path('submit-client/', views.submit_client, name='submit_client'),
    path('about/', views.about, name = 'about'),
    path('contact/', views.contact, name = 'contact'),
    path('shop/', views.shop, name = 'shop')

]