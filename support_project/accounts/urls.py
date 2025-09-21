from django.urls import path
from .views import user_login, user_logout, register, admin_dashboard, support_dashboard


urlpatterns = [
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('register/', register, name='register'),
    path('admin/dashboard/', admin_dashboard, name='admin_dashboard'),
   # path('support/dashboard/', support_dashboard, name='support_dashboard'),
    path('support/dashboard/', support_dashboard, name='support_dashboard'),
]
