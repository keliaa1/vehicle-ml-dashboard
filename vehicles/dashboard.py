import plotly.express as px
import plotly.offline as opy
import plotly.graph_objects as go

import pandas as pd

def frequency_table(df):
    # Simple counts
    manufacturer_counts = df['manufacturer'].value_counts().reset_index()
    manufacturer_counts.columns = ['Manufacturer', 'Count']

    # Convert to HTML using the correct method name: .to_html()
    table_html = manufacturer_counts.to_html(
        classes="table table-bordered table-striped table-sm",
        float_format='%.2f',
        justify='center'
    )
    return table_html


def vehicles_above_price(df):
    above_5000 = df[df['selling_price'] > 5000]
    table_html = above_5000.to_html(
        classes="table table-bordered table-striped table-sm",
        index=False
    )
    return table_html


def vehicles_by_manufacturer_transmission(df):
    result = df.groupby(['manufacturer', 'transmission','fuel_type','body_type'])['selling_price'].sum()
    table_html = result.to_frame('Total Selling Price').to_html(
        classes="table table-bordered table-striped table-sm"
    )
    return table_html
