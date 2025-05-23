
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "go_to_go.settings")
django.setup()

from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from app.models import Trail, TrailReview

User = get_user_model()

def populate_data():
    # --- USERS ---
    user1, _ = User.objects.get_or_create(
        username='john',
        defaults={
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john@example.com',
            'password': make_password('john123'),
            'account_status': True,
            'is_admin': False,
        }
    )

    user2, _ = User.objects.get_or_create(
        username='sarah',
        defaults={
            'first_name': 'Sarah',
            'last_name': 'Smith',
            'email': 'sarah@example.com',
            'password': make_password('sarah123'),
            'account_status': True,
            'is_admin': False,
        }
    )
    user3, _ = User.objects.get_or_create(
        username= 'admin',
        defaults={
            'first_name': 'Admin',
            'last_name': 'User',
            'email': 'admin@example.com',
            'password': make_password('admin123'),
            'account_status': True,
            'is_admin': True,
            'is_staff': True,
            'is_superuser': True,
        }
    )

    # --- TRAILS ---
    trail1 = Trail.objects.create(
        name='Gibberagong Track',
        location='Bobbin Head',
        gps_coordinates='-33.658,151.144',
        start_point='Gate 1',
        end_point='Bobbin lookout',
        distance=6.2,
        elevation_gain=150,
        difficulty_level='Intermediate',
        trail_type='Loop',
        estimated_time=2.5,
        trail_conditions=['Dry', 'Rocky'],
        accessibility=['Child-Friendly'],
        user_notes='Great family hike.',
        approval_status='Approved',
        submitted_by=user1
    )

    trail2 = Trail.objects.create(
        name='Royal Coast Track',
        location='Royal National Park',
        gps_coordinates='-34.092,151.057',
        start_point='Bundeena',
        end_point='Otford',
        distance=26.0,
        elevation_gain=500,
        difficulty_level='Advanced',
        trail_type='Point-to-Point',
        estimated_time=7.0,
        trail_conditions=['Steep', 'Wet'],
        accessibility=['Permit Required'],
        user_notes='Challenging but stunning views.',
        approval_status='Approved',
        submitted_by=user2
    )

    # --- TRAIL REVIEWS ---
    TrailReview.objects.create(
        trail=trail1,
        reviewer=user1,
        rating=4,
        comment="Lovely trail, great for a quick hike!"
    )

    TrailReview.objects.create(
        trail=trail1,
        reviewer=user2,
        rating=5,
        comment="Great views and well maintained."
    )

    TrailReview.objects.create(
        trail=trail2,
        reviewer=user1,
        rating=5,
        comment="Long but totally worth it!"
    )

    print(" Users, trails, and reviews added successfully!")

if __name__ == '__main__':
    populate_data()
