import csv

from django.utils import timezone

from blog.models import Post, Category, User

# Pfad zu Ihrer CSV-Datei
csv_file_path = 'posts.csv'


# Funktion zum Importieren von Post-Daten aus einer CSV-Datei
def import_posts_from_csv(csv_file_path):
    with open(csv_file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            # Es wird davon ausgegangen, dass Ihre CSV-Spalten wie folgt benannt sind: 'author', 'title', 'body', 'categories', 'published_at'

            # Den Benutzerautor finden oder Fehler auslösen, falls nicht vorhanden
            author = User.objects.get(username=row['author'])

            # Neuen Post erstellen
            post = Post()
            post.title = row['title']
            post.body = row['body']
            post.author = author

            # Published_at zu einem datetime umwandeln, wenn verfügbar
            if row['published_at']:
                post.published_at = timezone.datetime.strptime(row['published_at'], '%Y-%m-%d %H:%M:%S')
                post.published_at = post.published_at.replace(tzinfo=timezone.utc)

            # Post speichern
            post.save()

            # Kategorien hinzufügen, falls vorhanden (Sie müssen durch Komma getrennt sein)
            if row['categories']:
                categories = row['categories'].split(' ')
                for category_name in categories:
                    category, created = Category.objects.get_or_create(name=category_name.strip())
                    post.categories.add(category)

            # Speichern der ManyToMany-Relationen
            post.save()

            print(f'Post "{post.title}" wurde erfolgreich importiert.')


import_posts_from_csv(csv_file_path)
