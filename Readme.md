<!-- Sending email notifications for due-reminders -->
Make the folder structure as todo_app/management/commands/send_reminders.py

<!-- class Command(BaseCommand):
    help = 'Send automatic task reminders' -->
Creates the management command class. Django looks for Command class inside send_reminders.py.
help is just a description of the command — it appears if you run python manage.py help send_reminders.

<!-- def handle(self, *args, **kwargs): -->
This is the main function of the command.
Django calls this when you run:
<!-- python manage.py send_reminders -->
Anything inside handle() is executed.

<!-- today = timezone.now().date()
tomorrow = today + timedelta(days=1) -->
today is the current date (without time).
tomorrow is calculated by adding 1 day to today.
This lets the command find tasks due today or tomorrow.

<!-- tasks = Task.objects.filter(
    due_date__in=[today, tomorrow],
    status='pending'
) -->
Queries the database for all pending tasks where the due date is today or tomorrow.
__in is a Django filter to check if a field’s value is in a list ([today, tomorrow]).

<!-- count = 0 -->
Initializes a counter to keep track of how many emails are sent.

<!-- for task in tasks: -->
Loops through each task from the database query.

<!-- if task.user.email: -->
Checks if the task’s user has an email.
Only sends reminders to users who actually have an email address.

<!-- send_mail(
    subject=f"Reminder: {task.title}",
    message=f"Your task '{task.title}' is due on {task.due_date}",
    from_email=None,
    recipient_list=[task.user.email],
) -->
Sends the email. Explanation of each argument:
<!-- subject – the email subject line. Uses the task title. -->
message – the body of the email. Includes task title and due date.
<!-- from_email – email sender. None uses EMAIL_HOST_USER from your settings. -->
recipient_list – a list of recipient emails. In this case, just one user.
count += 1
<!-- self.stdout.write(f"Sent to {task.user.email}") -->
Increments the counter for every email sent.
<!-- Prints a message to the console (so you know which emails were sent). -->
self.stdout.write(self.style.SUCCESS(f"{count} reminder emails sent!"))
<!-- After all tasks are processed, prints a summary message. -->
self.style.SUCCESS() makes the text green in the terminal (just for readability).