
from django.urls import path
from .import views

urlpatterns = [

    # get products based on user id 
     path('get/products/<int:user_id>',views.get_user_data),

    # category and product urls
     path('get-categories/',views.category,name='category'),
     path('products',views.product,name='product'),

    # category based on id
     path('categories/<int:id>',views.product_id,name='product_id'),
     path('categories-products/',views.categories_products),

    path('user-category/', views.create_user_category, name='create_user_category'),
    path('user-products/', views.create_user_products, name='product'),
]