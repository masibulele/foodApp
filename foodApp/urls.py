
from django.urls import path
from . import views
from .views import IndexView, FoodDetailsView, CreateItemView,EditItemView, DeleteItemView

app_name = 'foodApp'

urlpatterns = [
    # path('',views.index, name='index'),
    path('',IndexView.as_view(),name='index'),
    # path('<int:id>/',views.details, name='details'),
    path('<int:pk>/',FoodDetailsView.as_view(), name='details'),
    # path('add/',views.create_item, name='add'),
    path('add/',CreateItemView.as_view(), name= 'add' ),
    # path('edit/<int:id>/',views.edit_item, name='edit'),
    path('edit/<int:pk>/',EditItemView.as_view(),name='edit'),
    # path('delete/<int:id>/',views.delete_item, name='delete'),
    path('delete/<int:pk>/',DeleteItemView.as_view() , name='delete'),
]