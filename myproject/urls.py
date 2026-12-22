"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from myapp import views
urlpatterns = [
    path("admin/", admin.site.urls),
    path("addcategory/",views.addcatogery),
    path("allcategory/",views.allcategory),
    path("singlecategory/<int:id>",views.singlecategory),
    path("delete/<int:id>",views.deletecat),
    path("updatecategory/<int:id>",views.updatecategory),
    path("addfood/",views.addfood),
    path("allfood/",views.allfood),
    path("singlefood/",views.singlefood),
    path("delete/<int:id>",views.deletefood),
    path("updatefood/<int:id>",views.updatefood),
    

]
