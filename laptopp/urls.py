from django.contrib import admin
from django.urls import path
from predictor import views
import pandas as pd

urlpatterns = [
path('admin/', admin.site.urls),
path('', views.home),
]