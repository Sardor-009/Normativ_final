from django.urls import path

from market.views import ProductCreateApiView, ProductListApiView, ProductRetrieveApiView, ProductDeleteApiView, \
        OrderCreateApiView, OrderListApiView, product_list_create_view, product_detail_view

urlpatterns = [
        path('product/create/',ProductCreateApiView.as_view()),
        path('product/list/',ProductListApiView.as_view()),
        path('product/retrieve/<int:pk>/',ProductRetrieveApiView.as_view()),
        path('product/delete/<int:pk>/',ProductDeleteApiView.as_view()),
        path('order/create/<int:pk>/',OrderCreateApiView.as_view()),
        path('order/list/',OrderListApiView.as_view()),

        #test
        path("test/product/list-create/",product_list_create_view),
        path("test/product/detail_view/<int:pk>/",product_detail_view),
]