from firstApp import views as app1


from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path("hola/", app1.display),
    path("tiempo/", app1.displeayDataTime)]
