from django.core.management.base import BaseCommand
from pages.models import Todos

class Command(BaseCommand):
    help = "Add starter todos to the database"

    def handle(self, *args, **options):
        todos = [
            ("Learn Django models", "Practice defining models, fields, and relationships."),
            ("Create Django migrations", "Generate and apply migrations for the pages app."),
            ("Build DRF endpoints", "Connect Django REST Framework views to application data."),
            ("Explore Django templates", "Practice template inheritance and context variables."),
        ]

        for name, description in todos:
            todo, created = Todos.objects.get_or_create(
                name=name,
                defaults={"description": description},
            )
            if created:
                self.stdout.write(f"Added todo: {name}")
            else:
                self.stdout.write(f"Todo already exists: {name}")

        self.stdout.write(self.style.SUCCESS("Seeding done"))