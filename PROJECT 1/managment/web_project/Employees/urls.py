from django.urls import  re_path
from .import views
urlpatterns=[ re_path(r'^$',views.index,name='index'),  
re_path('newStd/$',views.newStd,name='newStd'), 
re_path('createStd/$', views.createStd,name='createStd'), 
re_path('deleteStd/(\d+)$', views.deleteStd,name='deleteStd'), 
re_path('edit/(\d+)$', views.edit,name='edit'),  
re_path ('updateStd/(\d+)$', views.updateStd,name='updateStd'), 
re_path('searchID/$',views.searchID,name='searchID'),] 
