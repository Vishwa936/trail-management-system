from django.shortcuts import render
from .models import Trail, TrailReview
from django.db.models import Avg
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden


# Create your views here.
def landing_page(request):
    return render(request, 'app/index.html')
@login_required
def add_trail(request):
     if request.user.is_admin:
        return HttpResponseForbidden("Admins cannot submit trails.")
     else:
        return render(request, 'app/addTrail.html')
def user_login(request):
    return render(request, 'app/userLogin.html')
def user_register(request):
    return render(request, 'app/userRegistration.html')
def user_profile(request):
    return render(request,'app/userProfile.html')
def user_management(request):
    return render(request,'app/userManagement.html')

def search_trail(request):
    # Start with only approved trails
    trails = Trail.objects.filter(approval_status='Approved')

    # Read filters from GET request
    query = request.GET.get('q', '')
    difficulty = request.GET.get('difficulty', '')
    trail_type = request.GET.get('trail_type', '')
    min_distance = request.GET.get('min_distance', '')
    max_distance = request.GET.get('max_distance', '')

    # Apply filters
    if query:
        trails = trails.filter(name__icontains=query)

    if difficulty and difficulty != 'Any':
        trails = trails.filter(difficulty_level=difficulty)

    if trail_type and trail_type != 'Any':
        trails = trails.filter(trail_type=trail_type)

    if min_distance:
        trails = trails.filter(distance__gte=min_distance)

    if max_distance:
        trails = trails.filter(distance__lte=max_distance)

    return render(request, 'app/searchTrail.html', {
        'trails': trails,
        'count': trails.count()
    })

def trail_detail(request, trail_id):
    trail = get_object_or_404(Trail, pk=trail_id)
    return render(request, 'app/trailDetail.html', {'trail': trail})

def trail_reviews(request, trail_id):
    trail = get_object_or_404(TrailReview, fk=trail_id)

    avg_rating = trail.ratings.aggregate(Avg('rating'))['rating_avg']

    return render(request, 'app/trailDetail.html', {'trail': trail, 'avg_rating': avg_rating,})