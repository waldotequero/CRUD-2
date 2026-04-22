from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('insertdata/', views.insertdata, name='insertdata'),
    path('updatedata/<int:id>', views.updatedata, name='updatedata'),

]