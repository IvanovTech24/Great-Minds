from celery import shared_task
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from encyclopedia.models import Quote, Person, Influence
from gallery.models import Work, Category
import random


@shared_task
def send_welcome_email(user_email, username):
    subject = "Welcome to Great Minds!"
    message = f"Hello {username}! Thnak you for joining our community."
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user_email], fail_silently=False)

@shared_task
def send_quote_of_the_day():
    quotes = Quote
    if quotes.exists():
        quote = random.choices(quotes)
        print(f"Quote of the day: {quote.text} by {quote.person}")


@shared_task
def generate_stats_report():
    people_count = Person.objects.count()
    quotes_count = Quote.objects.count()
    works_count = Work.objects.count()
    influences_count = Influence.objects.count()
    categories_count = Category.objects.count()

    report_text = (
        f"Great Minds - System Statistics Report\n"
        f"--------------------------------------\n"
        f"People: {people_count}\n"
        f"Quotes: {quotes_count}\n"
        f"Works: {works_count}\n"
        f"Influences: {influences_count}\n"
        f"Categories: {categories_count}\n"
    )

    User = get_user_model()
    admin_emails = list(User.objects.filter(is_superuser=True).values_list('email', flat=True))

    if admin_emails:
        send_mail(
            subject="Great Minds - Daily Stats Report",
            message=report_text,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=admin_emails,
            fail_silently=True,
        )

    return report_text