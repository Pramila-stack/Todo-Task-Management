from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail
from todo_app.models import Task  # replace todo_app with your app name

class Command(BaseCommand):
    help = 'Send automatic task reminders'

    def handle(self, *args, **kwargs):
        today = timezone.now().date()
        tomorrow = today + timedelta(days=1)

        tasks = Task.objects.filter(
            due_date__in=[today, tomorrow],
            status='pending'
        )

        count = 0

        for task in tasks:
            if task.user.email:
                send_mail(
                    subject=f"Reminder: {task.title}",
                    message=f"Your task '{task.title}' is due on {task.due_date}",
                    from_email=None,
                    recipient_list=[task.user.email],
                )
                count += 1
                self.stdout.write(f"Sent to {task.user.email}")

        self.stdout.write(self.style.SUCCESS(f"{count} reminder emails sent!"))