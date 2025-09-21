from django.urls import path
from .views import StudentAPI 

from .views import Studentcheck

urlpatterns = [
    path('details/', StudentAPI.as_view()),
    path('details/<int:id>/', StudentAPI.as_view()),
    path('check/', Studentcheck.as_view())
]