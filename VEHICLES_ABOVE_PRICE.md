# Vehicles Above Price 5000

A page that shows all vehicles with a **selling price above 5000**, with all their details in one table.

## How to see it

1. Start the server:

   ```powershell
   cd D:\pyhon\vehicle_ml_dashboard
   .\venv\Scripts\Activate.ps1
   python manage.py runserver
   ```

2. Open http://127.0.0.1:8000/above-price/
   (or click **› Vehicles Above Price 5000** in the dashboard menu at http://127.0.0.1:8000/)

> Note: every vehicle in the CSV costs between 15,000 and 25,000, so all of them are above 5000 and the table shows all 10,000 vehicles.

## How I did it (4 small steps)

### 1. Filter the data — `vehicles/dashboard.py`

```python
def vehicles_above_price(df):
    # Keep only vehicles with selling price above 5000
    above_5000 = df[df['selling_price'] > 5000]

    # Convert to HTML table with all columns
    table_html = above_5000.to_html(
        classes="table table-bordered table-striped table-sm",
        index=False
    )
    return table_html
```

- `df['selling_price'] > 5000` checks each row (True / False).
- `df[...]` keeps only the True rows.
- `to_html()` turns the result into an HTML table with every column.

### 2. Make the view — `vehicles/views.py`

```python
def vehicles_above_price_view(request):
    df = pd.read_csv("dummy_data/vehicles_data_1000.csv")

    return render(request, "vehicles/above_price.html", {
        "vehicles_table": vehicles_above_price(df)
    })
```

It reads the CSV, filters it, and sends the table to the page.

### 3. Add the URL — `vehicles/urls.py`

```python
path("above-price/", vehicles_above_price_view, name="above_price"),
```

### 4. Show the table — `vehicles/templates/vehicles/above_price.html`

```html
<h1>Vehicles Above Price 5000</h1>
<a href="{% url 'dashboard' %}">&larr; Back to dashboard</a>
{{ vehicles_table|safe }}
```

`|safe` tells Django to show the table as HTML instead of plain text.

A link to this page was also added in the dashboard menu (`index.html`):

```html
<a class="list-group-item list-group-item-action ps-5" href="{% url 'above_price' %}">&rsaquo; Vehicles Above Price 5000</a>
```
