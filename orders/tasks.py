from celery import shared_task
from django.contrib.auth import get_user_model
from django.utils import timezone

from orders.models import Order, SellerNotification


def replace_seller_notification(seller, message, order=None):
    SellerNotification.objects.filter(seller=seller).delete()
    return SellerNotification.objects.create(
        seller=seller,
        order=order,
        message=message,
    )

@shared_task
def send_daily_order_summary():
    today = timezone.now().date()
    User = get_user_model()
    sellers = User.objects.filter(role='seller')

    for seller in sellers:
        count = Order.objects.filter(
            product__seller=seller,
            created_at__date=today,
        ).count()
        if count:
            replace_seller_notification(
                seller=seller,
                message=f"Daily summary: You received {count} order(s) today.",
            )

    return f"Summaries updated for {sellers.count()} seller(s)"
