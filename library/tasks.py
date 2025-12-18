import logging

from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

logger = logging.getLogger(__name__)


@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass


@shared_task
def check_overdue_loans():
    overdue_loans = (Loan.objects.filter(
        is_overdue=False,
        overdue_date__lt=timezone.now().date()
    ).select_related('book', 'member__user'))
    logger.info(f"Found {len(overdue_loans)} overdue loans")

    for loan in overdue_loans:
        try:
            member_user = loan.member.user
            send_mail(
                subject='Overdue Loan Reminder',
                message=f"Hi {member_user.username}\n\n The loan due date {loan.overdue_date.strftime('%B %d, %Y')} for book is passed.\n Please return as soon as possible.",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[member_user.email],
                fail_silently=False,
            )
        except Exception as e:
            logger.exception(f"Error sending mail: {e}")
