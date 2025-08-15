# assessor/urls.py
from django.urls import path
from . import views

app_name = 'assessor'  # Optional namespace

urlpatterns = [
    path('add/', views.add_risk, name='add-risk'),
    path('add-category/', views.add_category, name='add-category'),
    path('risks/', views.risk_list, name='risk-list'),
    # Add other paths here
]