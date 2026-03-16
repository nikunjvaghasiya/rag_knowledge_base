from django.urls import path
from . import views

app_name = 'documents'

urlpatterns = [
    path("", views.document_list_view, name="list"),
    path("upload/", views.document_upload_view, name="upload_document"),
]