from django.urls import path
from . import views

urlpatterns=[

    path('',views.home),
    path('bookdashboard/',views.book_list),
]