from django.urls import path
from .views import EntryListView, AddEntryView, EditEntryView, DeleteEntryView

urlpatterns = [
    path('', EntryListView.as_view(), name="entry_list"),
    path('add/', AddEntryView.as_view(), name="add_entry"),
    path('edit/<int:pk>/', EditEntryView.as_view(), name="edit_entry"),
    path('delete/<int:pk>/', DeleteEntryView.as_view(), name="delete_entry"),
]
