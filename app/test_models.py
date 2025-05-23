from django.test import TestCase
from django.contrib.auth import get_user_model
from app.models import Trail

class TrailModelTest(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com'
        )

    def test_create_trail(self):
        trail = Trail.objects.create(
            name="Sunset Hike",
            location="Blue Mountains",
            gps_coordinates="-33.713,150.311",
            start_point="Car Park",
            end_point="Lookout",
            distance=5.5,
            elevation_gain=250.0,
            difficulty_level="Beginner",
            trail_type="Loop",
            estimated_time=2.0,
            trail_conditions=["Dry", "Rocky"],
            accessibility=["Child-Friendly"],
            user_notes="Nice scenic trail.",
            submitted_by=self.user
        )

        self.assertEqual(trail.name, "Sunset Hike")
        self.assertEqual(trail.approval_status, "Pending")
        self.assertEqual(trail.submitted_by.username, "testuser")
        self.assertIn("Dry", trail.trail_conditions)
        self.assertIn("Child-Friendly", trail.accessibility)
