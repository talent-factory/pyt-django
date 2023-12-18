import plotly.express as px
import pandas as pd

# Beispiel DataFrame erstellen
data = {
    'x': [1, 2, 3, 4, 5],
    'y': [10, 15, 13, 18, 20]
}
df = pd.DataFrame(data)

# Streudiagramm mit Plotly und einem Pandas DataFrame erstellen
fig = px.scatter(df, x='x', y='y', title='Beispiel Scatter Plot mit Plotly und Pandas DataFrame')
fig.show()
