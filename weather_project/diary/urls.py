from django.urls import path
from . import views

app_name = 'diary'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('save/', views.save_entry_view, name='save'),
    path('history/', views.HistoryView.as_view(), name='history'),
    path('delete/<int:entry_id>/', views.delete_entry_view, name='delete'),
]