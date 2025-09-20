from django.contrib import admin
from django.urls import path
from mainapp.views import index, contacts, about, product, products

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),  # Главная
    path('contacts/', contacts, name='contacts'),
    path('about/', about, name='about'),
    path('product/', product, name='product'),
    path('products/', products, name='products'),
]
