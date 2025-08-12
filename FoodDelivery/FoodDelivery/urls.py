"""
URL configuration for FoodDelivery project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path, include
from FoodApp import views
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Sizzle Admin"
admin.site.site_title = "Sizzle Admin Portal"
admin.site.index_title = "Welcome to Sizzle Portal"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('FoodApp.urls')),

        path('', views.foodapp),
        path('home', views.foodapp),

        path('addfoods', views.addfood),
        path('deletefood/<int:FoodId>', views.deletefood),
        path('getfood/<int:FoodId>', views.getfood),
        path('editfood/<int:FoodId>', views.updatefood),
        path('allfood', views.showfood),

        path('addcustomer',views.addcust),
        path('deletecustomer/<int:CustId>',views.deletecust),
        path('getcustomer',views.getcust),
        path('editcustomer/<int:CustId>',views.updatecust),
        path('allcustomer',views.showcust),

        path('updatepasswd',views.updatepasswd),
        path('updatepassword',views.changepass),

        path('login', views.login),
    path('dologin',views.doLogin),
	path('logout',views.doLogout),   

    path('addtocart/<int:FoodId>',views.addcart),
	path('allcart',views.showcart),
	path('deletecart/<int:CartId>',views.delcart),
	path('updateqnty/<str:s>',views.updateQNT), 

    path('placeorder',views.placeorder),
	path('orders',views.getorder),
]

if settings.DEBUG:
	urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
