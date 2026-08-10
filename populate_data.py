import random
from books.models import Author, Book

names = ["Ahmed Al-Rashid", "Sarah Johnson", "Emily Carter", "Khalid Al-Otaibi"]
addresses = ["Riyadh, Saudi Arabia", "London, UK", "Jeddah, Saudi Arabia"]
titles = ["Introduction to Django", "Learning Python", "Web Development Basics", "Database Systems"]

authors = []
for name in names:
    a, _ = Author.objects.get_or_create(name=name, defaults={"address": random.choice(addresses)})
    authors.append(a)

for title in titles:
    Book.objects.get_or_create(title=title, defaults={
        "edition": random.randint(1, 5),
        "author": random.choice(authors),
        "publication_year": random.randint(1990, 2025),
    })

print(f"Done. Authors: {Author.objects.count()}, Books: {Book.objects.count()}")