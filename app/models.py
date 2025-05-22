from django.db import models
from multiselectfield import MultiSelectField
from django.contrib.auth.models import AbstractUser
from django.conf import settings




# Create your models here.

class Trail(models.Model):
    APPROVAL_STATUS_CHOICES = [('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')]

    trail_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    location = models.CharField(max_length=50)
    gps_coordinates = models.CharField(max_length=100, blank=True)
    start_point = models.CharField(max_length=255, blank=True)
    end_point = models.CharField(max_length=255, blank=True)
    distance = models.DecimalField(max_digits=5, decimal_places=2)
    elevation_gain = models.DecimalField(max_digits=5, decimal_places=2)
    difficulty_level = models.CharField(max_length=12, choices=[('Beginner','Beginner'),('Intermediate','Intermediate'),('Advanced','Advanced')])
    trail_type = models.CharField(max_length=20, choices=[
    ('Loop', 'Loop'),('Out & Back', 'Out & Back'),('Point-to-Point', 'Point-to-Point')])
    estimated_time = models.DecimalField(max_digits=4, decimal_places=2)
    trail_conditions = MultiSelectField(choices=[('Muddy', 'Muddy'),('Rocky', 'Rocky'),('Icy', 'Icy'),('Snowy', 'Snowy'),('Dry', 'Dry'),('Wet', 'Wet'),('Hilly', 'Hilly'),('Steep', 'Steep')], blank=True)
    photo = models.ImageField(upload_to='trail_photos/', blank=True)
    accessibility = MultiSelectField(choices=[('Wheelchair Accessible', 'Wheelchair Accessible'),('Child-Friendly', 'Child-Friendly'),('Dog-Friendly', 'Dog-Friendly'),('Permit Required', 'Permit Required')], blank=True)
    user_notes = models.TextField(blank=True)
    submitted_by = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='submitted_trails')
    approval_status = models.CharField(max_length=20, choices=APPROVAL_STATUS_CHOICES, default='Pending')
    admin_comments = models.TextField(blank=True)
    date_submitted = models.DateTimeField(auto_now_add=True)
    reviewed_by = models.ForeignKey(settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.SET_NULL,related_name='reviewed_trails')

class TrailReview(models.Model):
    review_id = models.AutoField(primary_key=True)
    trail = models.ForeignKey(Trail, on_delete=models.CASCADE,related_name='reviews') # This will let you use trail.reviews.all()
    reviewer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,related_name='trail_reviews') 
    rating  = models.IntegerField(choices=[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)])
    comment = models.TextField(blank=True)
    date_posted = models.DateTimeField(auto_now_add=True)

class User(AbstractUser):
    account_status = models.BooleanField(default=True)
    date_registered = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False)  

    def __str__(self):
        return self.username