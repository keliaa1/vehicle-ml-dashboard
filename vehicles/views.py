import pandas as pd
from django.shortcuts import render
from .dashboard import frequency_table, vehicles_above_price, vehicles_by_manufacturer_transmission

def dashboard_view(request):
    queryset = pd.read_csv("dummy_data/vehicles_data_1000.csv")
    df = pd.DataFrame(queryset)

    return render(request, "vehicles/index.html", {
        "frequency_table": frequency_table(df)
    })

def vehicles_above_price_view(request):
    df = pd.read_csv("dummy_data/vehicles_data_1000.csv")
    return render(request, "vehicles/above_price.html", {
        "vehicles_table": vehicles_above_price(df)
    })

def vehicles_grouped_view(request):
    df = pd.read_csv("dummy_data/vehicles_data_1000.csv")
    return render(request, "vehicles/grouped.html", {
        "grouped_table": vehicles_by_manufacturer_transmission(df)
    })
