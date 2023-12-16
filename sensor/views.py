# views.py
import os

import matplotlib.pyplot as plt
import pandas as pd
from django.conf import settings
from django.core.files.base import ContentFile
from django.shortcuts import render

from .forms import UploadFileForm


# noinspection DuplicatedCode
def read_sensor_data(file_object):
    # Ein Dictionary, um die Daten für jeden Sensor zu speichern
    data = {}

    # Hilfsvariablen
    current_sensor = None
    reading_data = False

    # Dateiobjekt (im Speicher) Zeile für Zeile lesen
    for line in file_object:

        # Zeilen sind normalerweise in Bytes, also konvertieren wir zu str
        line = line.decode('utf-8')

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


from io import BytesIO
from django.core.files.images import ImageFile


def handle_uploaded_file(file_object):
    sensor_data = read_sensor_data(file_object)

    # Ein temporäres Verzeichnis festlegen (z.B. /tmp), um die generierten Bilder zu speichern.
    temp_dir = '/tmp'

    image_files = []

    # Erstellen und Speichern der Abbildungen für jeden Sensor
    for sensor, data in sensor_data.items():
        # Erzeugung der Plots
        df = pd.DataFrame(data['measurements'], columns=['Measurements'])
        plt.figure(figsize=(10, 4))
        plt.plot(df['Measurements'], label=f"Sensor {sensor}")
        plt.title(f"Sensor {sensor} - Measurements over Time")
        plt.xlabel("Time (s)")
        plt.ylabel("Measurement Value")
        plt.legend()

        # Temporären BytesIO-Stream erzeugen, um das Bild zu speichern
        img_stream = BytesIO()
        plt.savefig(img_stream, format='png')
        img_stream.seek(0)  # Zurücksetzen des Streams auf den Anfang
        plt.close()  # Schließen der Figur, um Ressourcen zu sparen

        # Nachdem das Bild generiert wurde, speichern wir es in MEDIA_ROOT
        filename = f'{sensor}.png'
        image_content = ContentFile(img_stream.getvalue())
        file_path = os.path.join(settings.MEDIA_ROOT, filename)

        with open(file_path, 'wb') as f:
            f.write(image_content.read())

        # Die URL des Bildes relativ zu MEDIA_URL erzeugen
        image_files.append(os.path.join(settings.MEDIA_URL, filename))

    return image_files


def upload_and_visualize(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            image_urls = handle_uploaded_file(request.FILES['file'])
            print(image_urls)
            return render(request, 'sensor/visualize.html', {'image_urls': image_urls})
    else:
        form = UploadFileForm()
    return render(request, 'sensor/upload.html', {'form': form})
