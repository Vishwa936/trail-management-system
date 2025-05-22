from django.shortcuts import redirect, render
from .models import Trail, TrailReview
from django.db.models import Avg
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib.auth import authenticate, login, get_user_model


# Create your views here.
def landing_page(request):
    return render(request, 'app/index.html')
@login_required
def add_trail(request):
     if request.user.is_admin:
        return HttpResponseForbidden("Admins cannot submit trails.")
     else:
        return render(request, 'app/addTrail.html')
User = get_user_model()
def user_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = User.objects.get(email=email)
            user = authenticate(request, username=user.username, password=password)
        except User.DoesNotExist:
            user = None

        if user:
            login(request, user)
            return redirect('user_profile' if not user.is_admin else 'user_management')
        else:
            return render(request, 'app/userLogin.html', {'error': 'Invalid email or password'})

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
    review = get_object_or_404(TrailReview, fk=trail_id)

    avg_rating = review.ratings.aggregate(Avg('rating'))['rating_avg']

    return render(request, 'app/trailDetail.html', {'review': review, 'avg_rating': avg_rating,})

def add_review(request):
    if request.method == 'POST':
        rating = request.POST.get('rating')
        review_comment = request.POST.get('review_comment')

        # add validation

        TrailReview.objects.create(
            rating = rating,
            review_comment = review_comment
        )

    return render(request, 'trailDetail.html')