import matplotlib.pyplot as plt
import pandas as pd

# Beispiel DataFrame erstellen
data = {
    'x': [1, 2, 3, 4, 5],
    'y': [10, 15, 13, 18, 20]
}
df = pd.DataFrame(data)

# Streudiagramm mit matplotlib.pyplot und einem Pandas DataFrame erstellen
plt.scatter(df['x'], df['y'])
plt.title('Beispiel Scatter Plot mit Pandas DataFrame und Matplotlib')
plt.xlabel('X-Achse')
plt.ylabel('Y-Achse')
plt.show()
