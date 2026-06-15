from django.urls import path
from .views import home
from .controllers.product_controller import ProductController

urlpatterns = [

    path('', home, name='home'),

    # API endpoints
    path('api/products/', ProductController.as_view(), name='api_products'),
    path('api/products/<int:product_id>/', ProductController.as_view(), name='api_product_detail'),

]