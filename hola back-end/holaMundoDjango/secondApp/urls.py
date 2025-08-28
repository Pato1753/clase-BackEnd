
from secondApp import views as app2


from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path("segundaApp/", app2.secondDispley)]
