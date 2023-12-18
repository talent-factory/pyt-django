import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Beispiel DataFrame erstellen
data = {
    'x': [1, 2, 3, 4, 5],
    'y': [10, 15, 13, 18, 20]
}
df = pd.DataFrame(data)

# Streudiagramm mit Seaborn und einem Pandas DataFrame erstellen
sns.scatterplot(data=df, x='x', y='y')
plt.title('Beispiel Scatter Plot mit Seaborn und Pandas DataFrame')
plt.show()
