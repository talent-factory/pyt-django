import matplotlib.pyplot as plt
import pandas as pd


# noinspection DuplicatedCode
def read_sensor_data(file_path):
    # Ein Dictionary, um die Daten für jeden Sensor zu speichern
    data = {}

    # Hilfsvariablen
    current_sensor = None
    reading_data = False

    # Datei Zeile für Zeile lesen
    with open(file_path, 'r') as file:
        for line in file:
            # Eine neue Sensordaten-Sektion identifizieren
            if line.startswith("===== CH"):
                # Sensorbezeichnung extrahieren (z.B. "CH1")
                current_sensor = line.strip().split(" ")[1]
                data[current_sensor] = {
                    'metadata': [],
                    'measurements': []
                }
                reading_data = False  # Noch keine Messdaten lesen
                continue

            # Beginn der Metadaten-Markierung prüfen
            if line.startswith("{"):
                reading_data = True  # Metadaten lesen beginnen
                continue

            # Falls wir uns in einem Sensordatenabschnitt befinden...
            if current_sensor:
                # ... und Metadaten lesen sollen, fügen wir diese Zeile hinzu
                if reading_data:
                    if line.startswith("}"):  # Ende der Metadaten
                        reading_data = False
                    else:
                        data[current_sensor]['metadata'].append(line.strip())

                # ... andernfalls ist es eine Messdatenzeile
                elif not reading_data and line.strip() != '':
                    # Messdatenzeile zum Sensor hinzufügen
                    data[current_sensor]['measurements'].append(float(line.strip()))

    return data


if __name__ == "__main__":

    # Pfad zur Datei mit den Sensordaten
    path_to_file = 'sensor/test/data_file.sgn'

    sensor_data = read_sensor_data(path_to_file)

    # Alle Sensordaten als Pandas DataFrames und Visualisierung der Daten
    for sensor, values in sensor_data.items():
        # DataFrame für Messdaten
        df = pd.DataFrame(values['measurements'], columns=['Measurements'])

        # Plot
        plt.figure(figsize=(10, 4))
        plt.plot(df['Measurements'], label=f"Sensor {sensor}")
        plt.title(f"Sensor {sensor} - Measurements over Time")
        plt.xlabel("Time")
        plt.ylabel("Measurements")
        plt.legend()
        plt.show()
