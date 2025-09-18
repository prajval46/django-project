from django.urls import path
from .views import CreateTeacherParentView

urlpatterns=[
    path('create-parent-teacher/',CreateTeacherParentView.as_view(),name='create-parent-teacher'),
]