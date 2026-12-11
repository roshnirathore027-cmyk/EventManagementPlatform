

import csv
from decimal import Decimal, InvalidOperation

from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Count
from django.utils import timezone

from .models import Organization, Event, Registration


def home(request):
    return render(request, "events/home.html")


def signup_view(request):
    if request.method == "POST":
        organization_name = request.POST.get("organization_name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        phone = request.POST.get("phone", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")
        description = request.POST.get("description", "").strip()
        logo = request.FILES.get("logo")

        if not all([organization_name, email, phone, password, confirm_password]):
            messages.error(request, "Please fill all required fields!")
            return redirect("signup")

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("signup")

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("signup")

        if Organization.objects.filter(email=email).exists():
            messages.error(request, "Organization email already exists!")
            return redirect("signup")

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        Organization.objects.create(
            user=user,
            organization_name=organization_name,
            email=email,
            phone=phone,
            description=description,
            logo=logo
        )

        messages.success(request, "Registration successful! Please login.")
        return redirect("login")

    return render(request, "events/signup.html")


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        messages.error(request, "Invalid email or password!")
        return redirect("login")

    return render(request, "events/login.html")


def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect("login")

    organization = get_object_or_404(
        Organization,
        user=request.user
    )

    today = timezone.localdate()

    events = Event.objects.filter(
        organization=organization
    ).annotate(
        registered_count=Count("registrations")
    ).order_by("-created_at")

    for event in events:
        event.available_seats = max(
            event.capacity - event.registered_count, 0
        )

    total_events = events.count()

    active_events = events.filter(
        date__gte=today
    ).count()

    total_registrations = Registration.objects.filter(
        event__organization=organization
    ).count()

    upcoming_events = events.filter(
        date__gte=today
    ).order_by("date", "time")

    past_events = events.filter(
        date__lt=today
    ).order_by("-date")

    recent_registrations = Registration.objects.filter(
        event__organization=organization
    ).select_related(
        "event"
    ).order_by("-registered_at")[:5]

    return render(
        request,
        "events/dashboard.html",
        {
            "organization": organization,
            "events": events,
            "total_events": total_events,
            "active_events": active_events,
            "total_registrations": total_registrations,
            "upcoming_events": upcoming_events,
            "past_events": past_events,
            "recent_registrations": recent_registrations,
        }
    )


def logout_view(request):
    logout(request)
    return redirect("login")


def create_event_view(request):
    if not request.user.is_authenticated:
        return redirect("login")

    organization = get_object_or_404(
        Organization,
        user=request.user
    )

    if request.method == "POST":
        try:
            capacity = int(request.POST.get("capacity", 0))
            ticket_price = Decimal(request.POST.get("ticket_price", "0"))

            if capacity < 1 or ticket_price < 0:
                raise ValueError

        except (ValueError, InvalidOperation):
            messages.error(request, "Enter valid capacity and ticket price!")
            return redirect("create_event")

        Event.objects.create(
            organization=organization,
            title=request.POST.get("title", "").strip(),
            description=request.POST.get("description", "").strip(),
            date=request.POST.get("date"),
            time=request.POST.get("time"),
            venue=request.POST.get("venue", "").strip(),
            capacity=capacity,
            ticket_price=ticket_price,
            banner=request.FILES.get("banner")
        )

        messages.success(request, "Event created successfully!")
        return redirect("dashboard")

    return render(request, "events/create_event.html")


def edit_event_view(request, event_id):
    if not request.user.is_authenticated:
        return redirect("login")

    organization = get_object_or_404(
        Organization,
        user=request.user
    )

    event = get_object_or_404(
        Event,
        id=event_id,
        organization=organization
    )

    if request.method == "POST":
        try:
            capacity = int(request.POST.get("capacity", 0))
            ticket_price = Decimal(request.POST.get("ticket_price", "0"))

            if capacity < 1 or ticket_price < 0:
                raise ValueError

        except (ValueError, InvalidOperation):
            messages.error(request, "Enter valid capacity and ticket price!")
            return redirect("edit_event", event_id=event.id)

        registration_count = event.registrations.count()

        if capacity < registration_count:
            messages.error(
                request,
                "Capacity cannot be less than registered participants!"
            )
            return redirect("edit_event", event_id=event.id)

        event.title = request.POST.get("title", "").strip()
        event.description = request.POST.get("description", "").strip()
        event.date = request.POST.get("date")
        event.time = request.POST.get("time")
        event.venue = request.POST.get("venue", "").strip()
        event.capacity = capacity
        event.ticket_price = ticket_price

        if request.FILES.get("banner"):
            event.banner = request.FILES.get("banner")

        event.save()

        messages.success(request, "Event updated successfully!")
        return redirect("dashboard")

    return render(
        request,
        "events/edit_event.html",
        {"event": event}
    )


@require_POST
def delete_event_view(request, event_id):
    if not request.user.is_authenticated:
        return redirect("login")

    organization = get_object_or_404(
        Organization,
        user=request.user
    )

    event = get_object_or_404(
        Event,
        id=event_id,
        organization=organization
    )

    event.delete()
    messages.success(request, "Event deleted successfully!")

    return redirect("dashboard")


def public_events_view(request):
    events = Event.objects.all().order_by("date", "time")

    return render(
        request,
        "events/public_events.html",
        {"events": events}
    )


def public_event_detail_view(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    session_key = f"registered_event_{event.id}"
    registered_email = request.session.get(session_key)

    if request.method == "POST":
        participant_name = request.POST.get(
            "participant_name", ""
        ).strip()
        email = request.POST.get("email", "").strip().lower()
        phone = request.POST.get("phone", "").strip()

        if not participant_name or not email or not phone:
            messages.error(request, "Please fill all fields!")
            return redirect("public_event_detail", event_id=event.id)

        existing_registration = Registration.objects.filter(
            event=event,
            email__iexact=email
        ).exists()

        if existing_registration:
            request.session[session_key] = email
            messages.info(
                request,
                "You are already registered for this event!"
            )
            return redirect("public_event_detail", event_id=event.id)

        registration_count = Registration.objects.filter(
            event=event
        ).count()

        if registration_count >= event.capacity:
            messages.error(request, "Sorry! This event is fully booked.")
            return redirect("public_event_detail", event_id=event.id)

        Registration.objects.create(
            event=event,
            participant_name=participant_name,
            email=email,
            phone=phone
        )

        request.session[session_key] = email

        messages.success(request, "Registration successful!")
        return redirect("public_event_detail", event_id=event.id)

    registration_count = Registration.objects.filter(
        event=event
    ).count()

    remaining_seats = max(
        event.capacity - registration_count, 0
    )

    return render(
        request,
        "events/public_event_detail.html",
        {
            "event": event,
            "registered_count": registration_count,
            "remaining_seats": remaining_seats,
            "already_registered": bool(registered_email)
        }
    )


def participants_view(request, event_id):
    if not request.user.is_authenticated:
        return redirect("login")

    organization = get_object_or_404(
        Organization,
        user=request.user
    )

    event = get_object_or_404(
        Event,
        id=event_id,
        organization=organization
    )

    registrations = event.registrations.all().order_by("-registered_at")

    return render(
        request,
        "events/participants.html",
        {
            "event": event,
            "registrations": registrations
        }
    )


def export_participants_csv(request, event_id):
    if not request.user.is_authenticated:
        return redirect("login")

    organization = get_object_or_404(
        Organization,
        user=request.user
    )

    event = get_object_or_404(
        Event,
        id=event_id,
        organization=organization
    )

    registrations = event.registrations.all().order_by("-registered_at")

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = (
        f'attachment; filename="event_{event.id}_participants.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        "Registration ID",
        "Participant Name",
        "Email",
        "Phone",
        "Registration Date"
    ])

    for registration in registrations:
        writer.writerow([
            registration.id,
            registration.participant_name,
            registration.email,
            registration.phone,
            registration.registered_at
        ])

    return response
