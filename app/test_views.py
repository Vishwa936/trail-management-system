from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from app.models import Trail

User = get_user_model()
class SearchTrailViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.trail = Trail.objects.create(
            name='Test Trail',
            location='Test Location',
            distance=5.0,
            elevation_gain=100,
            difficulty_level='Beginner',
            trail_type='Loop',
            estimated_time=1.5,
            submitted_by=User.objects.create_user(username='john', email='john@example.com', password='pass'),
            approval_status='Approved'
        )

    def test_search_trail_get(self):
        response = self.client.get(reverse('search_trail'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Trail')

    def test_search_trail_filter_by_name(self):
        response = self.client.get(reverse('search_trail'), {'q': 'Test'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Trail')

class AddTrailViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='john',
            email='john@example.com',
            password='pass',
            is_admin=False
        )
        self.admin = User.objects.create_user(
            username='admin',
            email='admin@example.com',
            password='pass',
            is_admin=True
        )

    def test_add_trail_admin_forbidden(self):
        self.client.login(username='admin', password='pass')  #
        response = self.client.get(reverse('add_trail'))
        self.assertEqual(response.status_code, 403)

    def test_add_trail_user_access(self):
        self.client.login(username='john', password='pass')  
        response = self.client.get(reverse('add_trail'))
        self.assertEqual(response.status_code, 200)

class SubmitTrailViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='user1', email='user1@example.com', password='userpass')
        self.admin = User.objects.create_user(username='admin1', email='admin@example.com', password='adminpass', is_admin=True)

    def test_submit_trail_as_admin_forbidden(self):
        self.client.login(username='admin1', password='adminpass')
        response = self.client.post(reverse('submit_trail'))
        self.assertEqual(response.status_code, 403)

    def test_submit_trail_as_user_success(self):
        self.client.login(username='user1', password='userpass')
        response = self.client.post(reverse('submit_trail'), {
            'trail_name': 'Test Trail',
            'location': 'Test Location',
            'gps': '',
            'start_point': 'A',
            'end_point': 'B',
            'distance': 5.5,
            'elevation': 200,
            'difficulty': 'Beginner',
            'trail_type': 'Loop',
            'estimated_time': 1.5,
            'notes': 'Nice trail',
            'conditions': ['Dry', 'Rocky'],
            'accessibility': ['Child-Friendly']
        })
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('search_trail'))
        self.assertTrue(Trail.objects.filter(name='Test Trail').exists())

class UserLoginViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='testuser@example.com',
            password='testpass'
        )

    def test_login_success_redirects(self):
        response = self.client.post(reverse('login'), {
            'email': 'testuser@example.com',
            'password': 'testpass'
        })
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('search_trail'))

    def test_login_invalid_email_shows_error(self):
        response = self.client.post(reverse('login'), {
            'email': 'wrong@example.com',
            'password': 'testpass'
        }, follow=True)
        self.assertContains(response, 'No account found with that email.')

    def test_login_wrong_password_shows_error(self):
        response = self.client.post(reverse('login'), {
            'email': 'testuser@example.com',
            'password': 'wrongpass'
        }, follow=True)
        self.assertContains(response, 'Incorrect password. Please try again.')


class UserRegisterViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.register_url = reverse('register')
        self.User = get_user_model()
        self.existing_user = self.User.objects.create_user(
            username='existinguser',
            email='existing@example.com',
            password='password123'
        )

    def test_register_success(self):
        response = self.client.post(self.register_url, {
            'email': 'newuser@example.com',
            'password': 'newpassword123',
            'confirmPassword': 'newpassword123'
        })
        self.assertEqual(response.status_code, 302)  # Redirects to login
        self.assertRedirects(response, reverse('login'))
        self.assertTrue(self.User.objects.filter(email='newuser@example.com').exists())

    def test_register_password_mismatch(self):
        response = self.client.post(self.register_url, {
            'email': 'newuser@example.com',
            'password': 'newpassword123',
            'confirmPassword': 'wrongpassword'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Passwords do not match.")
        self.assertFalse(self.User.objects.filter(email='newuser@example.com').exists())

    def test_register_email_already_used(self):
        response = self.client.post(self.register_url, {
            'email': 'existing@example.com',
            'password': 'newpassword123',
            'confirmPassword': 'newpassword123'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Email already registered.")

class SearchTrailViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = get_user_model().objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

        # Create trails
        self.trail1 = Trail.objects.create(
            name='Ocean Walk',
            location='Coastal',
            distance=5,
            elevation_gain=100,
            difficulty_level='Beginner',
            trail_type='Loop',
            estimated_time=1.5,
            approval_status='Approved',
            submitted_by=self.user
        )
        self.trail2 = Trail.objects.create(
            name='Mountain Climb',
            location='Highlands',
            distance=10,
            elevation_gain=500,
            difficulty_level='Advanced',
            trail_type='Out & Back',
            estimated_time=4,
            approval_status='Pending',
            submitted_by=self.user
        )

    def test_search_view_status_code(self):
        response = self.client.get(reverse('search_trail'))
        self.assertEqual(response.status_code, 200)

    def test_search_only_approved_trails(self):
        response = self.client.get(reverse('search_trail'))
        self.assertContains(response, 'Ocean Walk')
        self.assertNotContains(response, 'Mountain Climb')

    def test_search_by_name(self):
        response = self.client.get(reverse('search_trail'), {'q': 'ocean'})
        self.assertContains(response, 'Ocean Walk')
        self.assertNotContains(response, 'Mountain Climb')
