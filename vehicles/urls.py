from django.urls import path
from .views import dashboard_view, vehicles_above_price_view, vehicles_grouped_view

urlpatterns = [
    path("", dashboard_view, name="dashboard"),
    path("above-price/", vehicles_above_price_view, name="above_price"),
    path("grouped/", vehicles_grouped_view, name="grouped"),
]
