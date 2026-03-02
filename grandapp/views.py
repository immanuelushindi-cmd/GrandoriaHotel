from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Room, Booking, ContactMessage


# ── Public pages ──────────────────────────────────────────────────────────────

def home(request):
    featured_rooms = Room.objects.filter(is_available=True, is_featured=True)[:4]
    all_rooms = Room.objects.filter(is_available=True)[:6]
    return render(request, 'index.html', {
        'featured_rooms': featured_rooms,
        'rooms': all_rooms,
    })


def rooms(request):
    all_rooms = Room.objects.filter(is_available=True)
    return render(request, 'rooms.html', {'rooms': all_rooms})


def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    other_rooms = Room.objects.filter(is_available=True).exclude(pk=pk)[:3]
    return render(request, 'room-details.html', {
        'room': room,
        'other_rooms': other_rooms,
    })


def booking(request):
    if request.method == 'POST':
        try:
            Booking.objects.create(
                room_id=request.POST['room'],
                guest_name=request.POST['guest_name'],
                guest_email=request.POST['guest_email'],
                phone=request.POST.get('phone', ''),
                check_in=request.POST['arrival_date'],
                check_out=request.POST['departure_date'],
                guest_count=request.POST['guest_count'],
                special_requests=request.POST.get('special_requests', ''),
            )
            messages.success(request, '🎉 Your reservation is confirmed! We will contact you shortly.')
        except Exception:
            messages.error(request, 'Something went wrong. Please try again.')
        return redirect('booking')

    rooms = Room.objects.filter(is_available=True)
    selected_room_id = request.GET.get('room')
    return render(request, 'booking.html', {
        'rooms': rooms,
        'selected_room_id': selected_room_id,
    })


def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            subject=request.POST['subject'],
            message=request.POST['message'],
        )
        messages.success(request, '✅ Your message has been sent. Thank you!')
        return redirect('contact')
    return render(request, 'contact.html')


# ── Static pages ──────────────────────────────────────────────────────────────

def about(request):       return render(request, 'about.html')
def amenities(request):   return render(request, 'amenities.html')
def location(request):    return render(request, 'location.html')
def restaurant(request):  return render(request, 'restaurant.html')
def offers(request):      return render(request, 'offers.html')
def events(request):      return render(request, 'events.html')
def gallery(request):     return render(request, 'gallery.html')
def terms(request):       return render(request, 'terms.html')
def privacy(request):     return render(request, 'privacy.html')

def page_not_found_view(request):
    return render(request, '404.html', status=404)

def handler404(request, exception):
    return render(request, '404.html', status=404)


# ── Management Dashboard ──────────────────────────────────────────────────────

def dashboard(request):
    return render(request, 'dashboard.html', {
        'rooms':            Room.objects.all(),
        'bookings':         Booking.objects.select_related('room').all(),
        'messages_list':    ContactMessage.objects.all(),
        'total_rooms':      Room.objects.count(),
        'total_bookings':   Booking.objects.count(),
        'pending_bookings': Booking.objects.filter(status='pending').count(),
        'unread_messages':  ContactMessage.objects.filter(is_read=False).count(),
    })


# ── Room CRUD ─────────────────────────────────────────────────────────────────

def dashboard_add_room(request):
    if request.method == 'POST':
        Room.objects.create(
            name=request.POST['name'],
            room_type=request.POST['room_type'],
            view_type=request.POST.get('view_type', ''),
            price_per_night=request.POST['price_per_night'],
            capacity=request.POST['capacity'],
            size_sqft=request.POST.get('size_sqft') or 0,
            description=request.POST['description'],
            is_available='is_available' in request.POST,
            is_featured='is_featured' in request.POST,
        )
        messages.success(request, '✅ Room added successfully!')
        return redirect('dashboard')
    return render(request, 'dashboard_room_form.html')


def dashboard_edit_room(request, pk):
    room = get_object_or_404(Room, pk=pk)
    if request.method == 'POST':
        room.name            = request.POST['name']
        room.room_type       = request.POST['room_type']
        room.view_type       = request.POST.get('view_type', '')
        room.price_per_night = request.POST['price_per_night']
        room.capacity        = request.POST['capacity']
        room.size_sqft       = request.POST.get('size_sqft') or 0
        room.description     = request.POST['description']
        room.is_available    = 'is_available' in request.POST
        room.is_featured     = 'is_featured' in request.POST
        room.save()
        messages.success(request, f'✅ "{room.name}" updated successfully!')
        return redirect('dashboard')
    return render(request, 'dashboard_room_form.html', {'room': room})


def dashboard_delete_room(request, pk):
    room = get_object_or_404(Room, pk=pk)
    if request.method == 'POST':
        name = room.name
        room.delete()
        messages.success(request, f'🗑️ "{name}" deleted.')
    return redirect('dashboard')


# ── Booking CRUD ──────────────────────────────────────────────────────────────

def dashboard_edit_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        booking.check_in         = request.POST['check_in']
        booking.check_out        = request.POST['check_out']
        booking.guest_count      = request.POST['guest_count']
        booking.status           = request.POST['status']
        booking.special_requests = request.POST.get('special_requests', '')
        booking.save()
        messages.success(request, f'✅ Booking for "{booking.guest_name}" updated!')
        return redirect('dashboard')
    return render(request, 'dashboard_booking_form.html', {'booking': booking})


def dashboard_delete_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        name = booking.guest_name
        booking.delete()
        messages.success(request, f'🗑️ Booking for "{name}" deleted.')
    return redirect('dashboard')


# ── Message CRUD ──────────────────────────────────────────────────────────────

def dashboard_view_message(request, pk):
    message = get_object_or_404(ContactMessage, pk=pk)
    if not message.is_read:
        message.is_read = True
        message.save()
    return render(request, 'dashboard_message.html', {'message': message})


def dashboard_delete_message(request, pk):
    message = get_object_or_404(ContactMessage, pk=pk)
    if request.method == 'POST':
        name = message.name
        message.delete()
        messages.success(request, f'🗑️ Message from "{name}" deleted.')
    return redirect('dashboard')
