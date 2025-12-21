from rest_framework.authtoken.views import obtain_auth_token
from django.urls import path
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
#from accounts.views import login

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('', include('api_orge.urls')),
    path('generate_token/',obtain_auth_token,name='auth'),
    #path("api/auth/login/", login),



]



