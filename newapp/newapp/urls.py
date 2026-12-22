"""
URL configuration for newapp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('categories/', views.categories),
    path('add-categories/', views.add_categories),
    path('view-categories/<int:id>/', views.view_categories),
    path('update-categories/<int:id>/', views.update_categories),
    path('delete-categories/<int:id>/', views.delete_categories),

    path('food/', views.food),
    path('add-food/', views.add_food),
    path('view-food/<int:id>/', views.view_food),
    path('update-food/<int:id>/', views.update_food),
    path('delete-food/<int:id>/', views.delete_food),


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
