from django.test import TestCase
from django.contrib.auth import get_user_model
from app.models import Trail, TrailReview

User = get_user_model()
class UserModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='johndoe',
            email='johndoe@example.com',
            password='securepass123'
        )

    def test_default_user_flags(self):
        self.assertTrue(self.user.account_status)
        self.assertFalse(self.user.is_admin)

    def test_user_str_method(self):
        self.assertEqual(str(self.user), 'johndoe')
        
class TrailModelTest(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com'
        )
        self.trail = Trail.objects.create(
            name='Test Trail',
            location='Test Location',
            distance=5.0,
            elevation_gain=100.0,
            difficulty_level='Beginner',
            trail_type='Loop',
            estimated_time=1.5,
            submitted_by=self.user,
        )

    def test_trail_str(self):
        self.assertEqual(str(self.trail.name), 'Test Trail')

    def test_trail_relationship(self):
        self.assertEqual(self.trail.submitted_by.email, 'test@example.com')
    
class TrailReviewModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='reviewer', email='reviewer@example.com', password='testpass'
        )
        self.trail = Trail.objects.create(
            name='Review Trail',
            location='Mount View',
            gps_coordinates='',
            start_point='',
            end_point='',
            distance=7.0,
            elevation_gain=300,
            difficulty_level='Intermediate',
            trail_type='Point-to-Point',
            estimated_time=3.0,
            submitted_by=self.user,
        )
        self.review = TrailReview.objects.create(
            trail=self.trail,
            reviewer=self.user,
            rating=4,
            comment="Very scenic!"
        )

    def test_review_rating(self):
        self.assertEqual(self.review.rating, 4)

    def test_review_relationship(self):
        self.assertEqual(self.review.trail.name, 'Review Trail')