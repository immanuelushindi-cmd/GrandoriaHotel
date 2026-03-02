from django.urls import path
from grandapp import views

urlpatterns = [
    # Public pages
    path('',                views.home,           name='home'),
    path('about/',          views.about,          name='about'),
    path('rooms/',          views.rooms,          name='rooms'),
    path('rooms/<int:pk>/', views.room_detail,    name='room_detail'),
    path('amenities/',      views.amenities,      name='amenities'),
    path('location/',       views.location,       name='location'),
    path('booking/',        views.booking,        name='booking'),
    path('contact/',        views.contact,        name='contact'),
    path('restaurant/',     views.restaurant,     name='restaurant'),
    path('offers/',         views.offers,         name='offers'),
    path('events/',         views.events,         name='events'),
    path('gallery/',        views.gallery,        name='gallery'),
    path('terms/',          views.terms,          name='terms'),
    path('privacy/',        views.privacy,        name='privacy'),
    path('404/',            views.page_not_found_view, name='404'),

    # Management dashboard
    path('dashboard/',      views.dashboard,      name='dashboard'),

    # Room CRUD
    path('dashboard/rooms/add/',          views.dashboard_add_room,    name='dashboard_add_room'),
    path('dashboard/rooms/<int:pk>/edit/',views.dashboard_edit_room,   name='dashboard_edit_room'),
    path('dashboard/rooms/<int:pk>/delete/',views.dashboard_delete_room,name='dashboard_delete_room'),

    # Booking CRUD
    path('dashboard/bookings/<int:pk>/edit/',  views.dashboard_edit_booking,  name='dashboard_edit_booking'),
    path('dashboard/bookings/<int:pk>/delete/',views.dashboard_delete_booking,name='dashboard_delete_booking'),

    # Message CRUD
    path('dashboard/messages/<int:pk>/',       views.dashboard_view_message,  name='dashboard_view_message'),
    path('dashboard/messages/<int:pk>/delete/',views.dashboard_delete_message,name='dashboard_delete_message'),
]
