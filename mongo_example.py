import matplotlib.pyplot as plt
import pandas as pd
from pymongo import MongoClient

# Ersetze 'meine_db' mit dem Namen deiner Datenbank
# und '<connection_string>' mit deinem Verbindungsstring zur MongoDB-Instanz
client = MongoClient('mongodb://localhost:27017/')
db = client['sensor']
collection = db['data']

# XY-Wertepaare als Beispiel
sensor_data = [
    {'x': 1, 'y': 0.70},
    {'x': 2, 'y': 1.45},
    {'x': 3, 'y': 2.25},
    # Füge weitere Daten hinzu
]

# Daten in der Collection speichern
collection.insert_many(sensor_data)

# Alle Dokumente aus der Collection holen
data_from_mongo = collection.find()

# Daten in einen Pandas DataFrame umwandeln
df = pd.DataFrame(list(data_from_mongo))

# Nicht benötigte Spalten entfernen, wie z.B. die MongoDB ID:
df = df.drop('_id', axis=1)

# Scatter-Plot erstellen
plt.scatter(df['x'], df['y'])
plt.title('Sensor Daten Visualisierung')
plt.xlabel('X Werte')
plt.ylabel('Y Werte')
plt.show()
