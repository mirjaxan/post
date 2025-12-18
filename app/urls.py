from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
    admin_panel,
    update_order_status
)

urlpatterns = [
    path('', ProductListView.as_view(), name='product_list'),
    path('product/<slug:slug>/', ProductDetailView.as_view(), name='product_detail'),
    path('product/add/', ProductCreateView.as_view(), name='product_add'),
    path('product/<slug:slug>/edit/', ProductUpdateView.as_view(), name='product_edit'),
    path('product/<slug:slug>/delete/', ProductDeleteView.as_view(), name='product_delete'),
    path('fgyxuweingfyuwigdtyiusgbcyegwudibveydvsauinxvbeuyvdnsquib/', admin_panel, name='admin_panel'),
    path('admin-panel/update-status/<int:order_id>/', update_order_status, name='update_order_status'),
    path('update-order/<int:order_id>/', update_order_status, name='update_order_status'),
]
