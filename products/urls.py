from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.WheelListView.as_view(), name='wheel_list'),
    path('wheel/<slug:slug>/', views.wheel_detail, name='wheel_detail'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('category/<slug:slug>/subcategories/', views.category_subcategories, name='category_subcategories'),
    path('advertisement/<int:pk>/', views.advertisement_detail, name='advertisement_detail'),
    path('admin/category/<int:category_id>/subcategories/', views.get_subcategories_json, name='get_subcategories_json'),
    path('favorites/toggle/<int:advertisement_id>/', views.toggle_favorite, name='toggle_favorite'),
    path('favorites/', views.favorites_list, name='favorites_list'),
]
