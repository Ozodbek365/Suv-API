from django.urls import path
from main.views import *
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [
    path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('suv/', SuvListCreateAPIView.as_view()),
    path('suv/<int:pk>/', SuvDetailAPIView.as_view()),
    path('mijoz/', MijozListCreateAPIView.as_view()),
    path('mijoz/<int:pk>/', MijozDetailAPIView.as_view()),
]

urlpatterns += [
    path('buyurtma/', BuyurtmaListCreateView.as_view()),
    path('buyurtma/<int:pk>/', BuyurtmaDetailView.as_view()),
    path('adminlar/', AdminListView.as_view()),
    path('adminlar/<int:pk>/', AdminDetailView.as_view()),
    path('haydovchilar/', HaydovchiListView.as_view()),
    path('haydovchilar/<int:pk>/', HaydovchiDetailView.as_view()),
]