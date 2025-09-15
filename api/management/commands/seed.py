from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from api.models import Project
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seed database with users and projects'

    def handle(self, *args, **options):
        # Create trainer and trainees
        if not User.objects.filter(username='trainer1@example.com').exists():
            User.objects.create_user(username='trainer1@example.com', email='trainer1@example.com', password='password123', is_staff=True)
        if not User.objects.filter(username='trainee1@example.com').exists():
            User.objects.create_user(username='trainee1@example.com', email='trainee1@example.com', password='password123', is_staff=False)
        if not User.objects.filter(username='trainee2@example.com').exists():
            User.objects.create_user(username='trainee2@example.com', email='trainee2@example.com', password='password123', is_staff=False)

        # seed 15 projects if none exist
        if Project.objects.count() == 0:
            for i in range(1,16):
                Project.objects.create(
                    title=f'Sample Project {i}',
                    description=f'This is the description for sample project {i}. Practices: CRUD, deadlines, priorities.',
                    assignedTo=('trainee2@example.com' if i%3==0 else 'trainee1@example.com'),
                    priority=('high' if i%3==0 else ('medium' if i%3==1 else 'low')),
                    dueDate=(timezone.now().date() + timezone.timedelta(days=i)),
                    status=('completed' if i%4==0 else ('inprogress' if i%4==1 else 'new'))
                )
            self.stdout.write(self.style.SUCCESS('Seeded 15 projects'))
        else:
            self.stdout.write('Projects already exist')
