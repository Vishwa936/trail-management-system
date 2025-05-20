# populate_data.py
import os
import django


# Configure Django settings
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "go_to_go.settings")
django.setup()
from app.models import Trail

def populate_data():
    trails = [
        Trail(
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
            approval_status='Approved'
        ),
        Trail(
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
            approval_status='Approved'
        )
    ]

    Trail.objects.bulk_create(trails)
    print("Dummy trails added successfully!")

if __name__ == '__main__':
    populate_data()
