from django.contrib import admin
from django.urls import path
from .views import GetAdminUserList, UpdateAdminUser, AddAdminUser, DeleteAdminUser, LogautAdminUser, group_list, group_create, group_edit, group_delete
from django.contrib.auth.views import LoginView
from django.urls import include
from .views import dashboard_redirect

urlpatterns = [
    path('list', GetAdminUserList, name='get'),
    path("create/", AddAdminUser, name = "create"),
    path("update/<int:id>", UpdateAdminUser, name = "update"),
    path("delete/<int:id>", DeleteAdminUser, name = "delete"),
    path('admin/', admin.site.urls),
    path('logout/', LogautAdminUser, name='logout'),
    path('', LoginView.as_view(template_name='login.html'), name = 'login'),
    path('groups/', group_list, name='group_list'),
    path('groups/create/', group_create, name='group_create'),
    path('groups/<int:pk>/edit/', group_edit, name='group_edit'),
    path('groups/<int:pk>/delete/', group_delete, name='group_delete'),
    path('shop/', include('shop.urls')),
    path('dashboard/', dashboard_redirect, name='dashboard'),
]