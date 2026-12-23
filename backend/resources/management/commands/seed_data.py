from getpass import getpass

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
from django.db import transaction

from accounts.models import User
from resources.models import Department, LectureHall
from datetime import datetime, time, timedelta

from django.utils import timezone
from django.db.models import Q

from bookings.models import Booking, BookingHistory
from notifications.models import Notification


class Command(BaseCommand):

    help = "Create shared sample data for development and testing"

    @transaction.atomic
    def handle(self, *args, **options):

        if not settings.DEBUG:
            raise CommandError(
                "Sample data can only be created in development mode."
            )

        self.stdout.write("Creating sample data...")

        self.seed_departments()
        self.seed_lecture_halls()
        self.seed_users()
        self.seed_bookings()
        self.seed_booking_history()
        self.seed_notifications()


        self.stdout.write(
            self.style.SUCCESS("Sample data created successfully!")
        )

    def seed_departments(self):

        departments = [
            ("DEMO-CST", "Demo Computer Science"),
            ("DEMO-ICT", "Demo Information Technology"),
            ("DEMO-ENG", "Demo Engineering"),
            ("DEMO-MGT", "Demo Management"),
        ]

        for code, name in departments:

            department, created = Department.objects.get_or_create(
                code=code,
                defaults={"name": name},
            )

            if created:
                self.stdout.write(
                    f"Department created: {department.name}"
                )
            else:
                self.stdout.write(
                    f"Department already exists: {department.name}"
                )

    def seed_lecture_halls(self):

        halls = [
            (
                "DEMO-LH-01",
                60,
                "Building A - Ground Floor",
                "Projector, Wi-Fi",
                True,
            ),
            (
                "DEMO-LH-02",
                120,
                "Building A - First Floor",
                "Projector, AC",
                True,
            ),
            (
                "DEMO-LH-03",
                80,
                "Building B - Ground Floor",
                "Projector, Whiteboard",
                True,
            ),
            (
                "DEMO-LH-04",
                150,
                "Building B - First Floor",
                "Projector, Sound System",
                True,
            ),
            (
                "DEMO-LH-05",
                40,
                "Building C - Ground Floor",
                "Whiteboard, Wi-Fi",
                True,
            ),
            (
                "DEMO-LH-06",
                200,
                "Building C - First Floor",
                "Projector, AC, Sound System",
                False,
            ),
        ]

        for name, capacity, location, facilities, is_active in halls:

            hall, created = LectureHall.objects.get_or_create(
                name=name,
                defaults={
                    "capacity": capacity,
                    "location": location,
                    "facilities": facilities,
                    "is_active": is_active,
                },
            )

            if created:
                self.stdout.write(
                    f"Lecture hall created: {hall.name}"
                )
            else:
                self.stdout.write(
                    f"Lecture hall already exists: {hall.name}"
                )


    def seed_users(self):

        users = [
            (
                "demo_admin",
                "Demo",
                "Administrator",
                User.Role.ADMIN,
                None,
                None,
                "",
            ),
            (
                "demo_lecturer01",
                "Demo",
                "Lecturer One",
                User.Role.LECTURER,
                "DEMO-CST",
                None,
                "",
            ),
            (
                "demo_lecturer02",
                "Demo",
                "Lecturer Two",
                User.Role.LECTURER,
                "DEMO-ICT",
                None,
                "",
            ),
            (
                "demo_lecturer03",
                "Demo",
                "Lecturer Three",
                User.Role.LECTURER,
                "DEMO-ENG",
                None,
                "",
            ),
            (
                "demo_studentrep01",
                "Demo",
                "Student One",
                User.Role.STUDENT,
                "DEMO-CST",
                "DEMO-STU-001",
                "2023/2024",
            ),
            (
                "demo_studentrep02",
                "Demo",
                "Student Two",
                User.Role.STUDENT,
                "DEMO-ICT",
                "DEMO-STU-002",
                "2023/2024",
            ),
            (
                "demo_studentrep03",
                "Demo",
                "Student Three",
                User.Role.STUDENT,
                "DEMO-MGT",
                "DEMO-STU-003",
                "2024/2025",
            ),
        ]

        new_users = [
            data for data in users
            if not User.objects.filter(username=data[0]).exists()
        ]

        if not new_users:
            self.stdout.write("All sample users already exist.")
            return

        password = getpass("Enter local sample user password: ")
        confirmation = getpass("Confirm password: ")

        if not password or password != confirmation:
            raise CommandError("Passwords must match and cannot be empty.")

        for data in new_users:

            (
                username,
                first_name,
                last_name,
                role,
                department_code,
                registration_number,
                batch,
            ) = data

            department = (
                Department.objects.get(code=department_code)
                if department_code
                else None
            )

            email = f"{username}@example.test"

            temporary_user = User(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=email,
            )

            try:
                validate_password(password, user=temporary_user)
            except ValidationError as error:
                raise CommandError(" ".join(error.messages))

            user = User.objects.create_user(
                username=username,
                password=password,
                email=email,
                first_name=first_name,
                last_name=last_name,
                role=role,
                department=department,
                registration_number=registration_number,
                batch=batch,
                is_active=True,
            )

            self.stdout.write(
                f"User created: {user.username} ({user.role})"
            )           
    
    def seed_bookings(self):

        today = timezone.localdate()
        status = Booking.Status
        booking_type = Booking.BookingType

        records = {}

        def add_booking(
            code,
            purpose,
            username,
            hall_number,
            day_offset,
            start_hour,
            end_hour,
            attendance,
            booking_status,
            kind=booking_type.BOOKING,
            department_code=None,
            reason="",
            original=None,
        ):

            purpose = f"{code} | {purpose}"

            existing = Booking.objects.filter(
                purpose=purpose
            ).first()

            if existing:
                records[code] = existing

                self.stdout.write(
                    f"Booking already exists: {purpose}"
                )
                return

            user = User.objects.get(username=username)

            hall = LectureHall.objects.get(
                name=f"DEMO-LH-{hall_number:02d}"
            )

            department = (
                Department.objects.get(code=department_code)
                if department_code
                else user.department
            )

            booking_date = today + timedelta(days=day_offset)

            start_at = timezone.make_aware(
                datetime.combine(
                    booking_date,
                    time(start_hour, 0)
                )
            )

            end_at = timezone.make_aware(
                datetime.combine(
                    booking_date,
                    time(end_hour, 0)
                )
            )

            if attendance > hall.capacity:
                raise CommandError(
                    f"Attendance exceeds capacity: {hall.name}"
                )

            if booking_status in [
                status.PENDING,
                status.CONFIRMED,
            ]:

                if not hall.is_active:
                    raise CommandError(
                        f"Lecture hall is inactive: {hall.name}"
                    )

                conflict = Booking.objects.filter(
                    hall=hall,
                    start_at__lt=end_at,
                    end_at__gt=start_at,
                ).filter(
                    Q(status=status.CONFIRMED)
                    | Q(
                        status=status.PENDING,
                        start_at__gt=timezone.now(),
                    )
                ).exists()

                if conflict:
                    raise CommandError(
                        f"Existing reservation conflict: {purpose}"
                    )

            booking = Booking.objects.create(
                hall=hall,
                requested_by=user,
                department=department,
                booking_type=kind,
                start_at=start_at,
                end_at=end_at,
                attendance=attendance,
                purpose=purpose,
                status=booking_status,
                reason=reason,
                reschedule_of=records.get(original),
            )

            records[code] = booking

            self.stdout.write(
                f"Booking created: {purpose} ({booking_status})"
            )

        # -------------------------
        # BOOKING REQUESTS
        # -------------------------

        add_booking(
            "DEMO-B01", "Python Programming Lecture",
            "demo_lecturer01", 1, 1, 9, 10, 45,
            status.PENDING,
        )

        add_booking(
            "DEMO-B02", "Student Group Workshop",
            "demo_studentrep01", 2, 1, 10, 11, 80,
            status.PENDING,
        )

        add_booking(
            "DEMO-B03", "Database Systems Lecture",
            "demo_lecturer02", 3, 1, 9, 11, 60,
            status.CONFIRMED,
        )

        add_booking(
            "DEMO-B04", "Academic Staff Meeting",
            "demo_admin", 4, 2, 9, 10, 50,
            status.CONFIRMED,
            department_code="DEMO-CST",
        )

        add_booking(
            "DEMO-B05", "Revision Session",
            "demo_studentrep02", 1, 1, 9, 10, 40,
            status.REJECTED,
            reason="Conflicting reservation",
        )

        add_booking(
            "DEMO-B06", "Engineering Workshop",
            "demo_lecturer03", 2, 2, 11, 12, 70,
            status.CANCELLED,
            reason="Workshop postponed",
        )

        add_booking(
            "DEMO-B07", "Management Discussion",
            "demo_studentrep03", 1, -1, 9, 10, 30,
            status.EXPIRED,
            reason="Request was not approved before start time",
        )

        add_booking(
            "DEMO-B08", "Completed Programming Lecture",
            "demo_lecturer01", 3, -2, 9, 10, 50,
            status.CONFIRMED,
        )

        # Approved rescheduling example

        add_booking(
            "DEMO-B09", "Original Database Lecture",
            "demo_lecturer02", 2, 3, 9, 10, 60,
            status.RESCHEDULED,
            reason="Replaced by approved reschedule",
        )

        add_booking(
            "DEMO-B10", "Rescheduled Database Lecture",
            "demo_lecturer02", 3, 3, 10, 11, 60,
            status.CONFIRMED,
            original="DEMO-B09",
        )

        # Pending rescheduling example

        add_booking(
            "DEMO-B11", "Management Seminar",
            "demo_studentrep03", 4, 4, 9, 10, 35,
            status.CONFIRMED,
        )

        add_booking(
            "DEMO-B12", "Management Seminar Reschedule",
            "demo_studentrep03", 5, 4, 10, 11, 35,
            status.PENDING,
            original="DEMO-B11",
        )

        # -------------------------
        # TIMETABLES
        # -------------------------

        add_booking(
            "DEMO-T01", "Object-Oriented Programming",
            "demo_admin", 4, 1, 14, 16, 100,
            status.CONFIRMED,
            kind=booking_type.TIMETABLE,
            department_code="DEMO-CST",
        )

        add_booking(
            "DEMO-T02", "Computer Networks",
            "demo_admin", 1, 2, 9, 11, 50,
            status.CONFIRMED,
            kind=booking_type.TIMETABLE,
            department_code="DEMO-ICT",
        )

        add_booking(
            "DEMO-T03", "Engineering Mathematics",
            "demo_admin", 2, 3, 14, 16, 90,
            status.CONFIRMED,
            kind=booking_type.TIMETABLE,
            department_code="DEMO-ENG",
        )

        add_booking(
            "DEMO-T04", "Business Management",
            "demo_admin", 5, 5, 9, 11, 35,
            status.CONFIRMED,
            kind=booking_type.TIMETABLE,
            department_code="DEMO-MGT",
        )

        # -------------------------
        # MAINTENANCE BLOCKS
        # -------------------------

        add_booking(
            "DEMO-M01", "Projector Maintenance",
            "demo_admin", 5, 1, 8, 12, 0,
            status.CONFIRMED,
            kind=booking_type.MAINTENANCE,
        )

        add_booking(
            "DEMO-M02", "Air Conditioning Maintenance",
            "demo_admin", 3, 2, 13, 15, 0,
            status.CONFIRMED,
            kind=booking_type.MAINTENANCE,
        )
    
    def seed_booking_history(self):

        admin = User.objects.get(username="demo_admin")
        status = Booking.Status

        bookings = Booking.objects.filter(
            purpose__startswith="DEMO-",
            requested_by__username__startswith="demo_",
        )

        for booking in bookings:

            if booking.history.exists():
                self.stdout.write(
                    f"History already exists: {booking.purpose}"
                )
                continue

            # Initial booking status
            initial_status = (
                status.CONFIRMED
                if (
                    booking.requested_by.role == User.Role.ADMIN
                    or booking.booking_type != Booking.BookingType.BOOKING
                )
                else status.PENDING
            )

            if booking.booking_type == Booking.BookingType.TIMETABLE:
                initial_action = "Timetable created"

            elif booking.booking_type == Booking.BookingType.MAINTENANCE:
                initial_action = "Maintenance block created"

            elif booking.reschedule_of_id:
                initial_action = "Reschedule requested"

            else:
                initial_action = "Booking created"

            BookingHistory.objects.create(
                booking=booking,
                actor=booking.requested_by,
                action=initial_action,
                previous_status="",
                new_status=initial_status,
                details="Sample reservation created.",
            )

            if booking.status == initial_status:
                continue

            if booking.status == status.CONFIRMED:

                action = (
                    "Reschedule approved"
                    if booking.reschedule_of_id
                    else "Booking approved"
                )

                actor = admin

            elif booking.status == status.REJECTED:

                action = "Booking rejected"
                actor = admin

            elif booking.status == status.CANCELLED:

                action = "Booking cancelled"
                actor = booking.requested_by

            elif booking.status == status.EXPIRED:

                action = "Booking expired"
                actor = None

            elif booking.status == status.RESCHEDULED:

                # Original booking was approved before rescheduling.
                BookingHistory.objects.create(
                    booking=booking,
                    actor=admin,
                    action="Booking approved",
                    previous_status=initial_status,
                    new_status=status.CONFIRMED,
                    details="Original reservation approved.",
                )

                initial_status = status.CONFIRMED
                action = "Booking rescheduled"
                actor = admin

            else:

                continue

            BookingHistory.objects.create(
                booking=booking,
                actor=actor,
                action=action,
                previous_status=initial_status,
                new_status=booking.status,
                details=booking.reason or action,
            )

            self.stdout.write(
                f"History created: {booking.purpose}"
            )

    def seed_notifications(self):

        notifications = [
            (
                "demo_admin",
                "DEMO-B01",
                "New booking request",
                "Lecturer One requested a lecture hall.",
                False,
            ),
            (
                "demo_admin",
                "DEMO-B02",
                "New booking request",
                "Student One submitted a workshop booking.",
                False,
            ),
            (
                "demo_admin",
                "DEMO-B12",
                "Reschedule request",
                "Student Three requested a new time slot.",
                False,
            ),
            (
                "demo_lecturer01",
                "DEMO-B01",
                "Booking submitted",
                "Your booking request is pending approval.",
                False,
            ),
            (
                "demo_lecturer02",
                "DEMO-B03",
                "Booking approved",
                "Your Database Systems lecture was approved.",
                False,
            ),
            (
                "demo_studentrep02",
                "DEMO-B05",
                "Booking rejected",
                "Your request was rejected due to a conflict.",
                False,
            ),
            (
                "demo_lecturer03",
                "DEMO-B06",
                "Booking cancelled",
                "Your Engineering Workshop was cancelled.",
                True,
            ),
            (
                "demo_studentrep03",
                "DEMO-B07",
                "Booking expired",
                "Your request expired before approval.",
                True,
            ),
            (
                "demo_lecturer02",
                "DEMO-B10",
                "Reschedule approved",
                "Your new lecture reservation was confirmed.",
                False,
            ),
            (
                "demo_studentrep03",
                "DEMO-B12",
                "Reschedule submitted",
                "Your original booking remains confirmed "
                "until your reschedule request is approved.",
                False,
            ),
        ]

        for username, code, title, message, is_read in notifications:

            user = User.objects.get(username=username)

            booking = Booking.objects.get(
                purpose__startswith=f"{code} | "
            )

            notification, created = Notification.objects.get_or_create(
                recipient=user,
                booking=booking,
                title=title,
                defaults={
                    "message": message,
                    "is_read": is_read,
                },
            )

            if created:
                self.stdout.write(
                    f"Notification created: {username} - {title}"
                )
            else:
                self.stdout.write(
                    f"Notification already exists: {username} - {title}"
                )        
