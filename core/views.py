from django.shortcuts import render
from django.http import JsonResponse
from .models import LaundryOrder
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.utils.dateparse import parse_datetime
import json


def home(request):
    return render(request, 'core/index.html')



def coming_soon(request):
    return render(request, "core/coming_soon.html")


def track_order(request):
    if request.method == "GET":
        raw_input = request.GET.get('order_id', '').strip()

        # Remove '#' if user enters #phoneNumber
        phone_number = raw_input.replace('#', '')

        try:
            # Get the most recent order for this phone number
            order = LaundryOrder.objects.filter(phone=phone_number).latest('pickup_date')

            return JsonResponse({
                'found': True,
                'order_id': order.order_id,  # You may want to show the generated ID too
                'name': order.name,
                'status': order.status,
                'pickup_date': order.pickup_date.strftime('%d %B %Y, %I:%M %p'),
                'area': order.area,
                'item': order.item
            })
        except LaundryOrder.DoesNotExist:
            return JsonResponse({'found': False, 'message': 'Order not found.'})



@csrf_exempt
@require_POST
def schedule_pickup(request):
    data = json.loads(request.body)

    name = data.get('name')
    phone = data.get('phone')
    area = data.get('area')
    address = data.get('address')
    item = data.get('item')

    if not all([name, phone, area, address, item]):
        return JsonResponse({'success': False, 'message': 'All fields are required.'})

    order = LaundryOrder.objects.create(
        name=name,
        phone=phone,
        area=area,
        address=address,
        item=item
    )

    return JsonResponse({
        'success': True,
        'message': 'Pickup scheduled successfully!',
        'order_id': order.order_id
    })
