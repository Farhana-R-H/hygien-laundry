
import uuid
from django.db import models

class LaundryOrder(models.Model):
    STATUS_CHOICES = [
        ('Ordered', 'Ordered'),
        ('In Process', 'In Process'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
    ]

    order_id = models.CharField(max_length=20, unique=True, editable=False)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    area = models.CharField(max_length=100)
    address = models.TextField()
    item = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Ordered')
    pickup_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.order_id:
            unique_id = uuid.uuid4().hex[:8].upper()
            self.order_id = f'#{unique_id}'
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.order_id} - {self.name}'

