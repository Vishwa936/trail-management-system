from django.contrib import messages
from django.shortcuts import redirect, render
from .models import Trail, TrailReview
from django.db.models import Avg
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib.auth import authenticate, login, get_user_model, logout
from django.contrib.auth.hashers import make_password

# Create your views here.
def landing_page(request):
    return render(request, 'app/index.html')

def user_logout(request):
    logout(request)
    return redirect('landing_page')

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
            # Authenticate using username (not email)
            user = authenticate(request, username=user.username, password=password)
            if user:
                login(request, user)
                return redirect('search_trail' if not user.is_admin else 'admin_landing')
            else:
                messages.error(request, 'Incorrect password. Please try again.')
                return redirect('login')
        except User.DoesNotExist:
            messages.error(request, 'No account found with that email.')
            return redirect('login')

    return render(request, 'app/userLogin.html')

@login_required
def admin_landing(request):
    if not request.user.is_admin:
        return HttpResponseForbidden("Access denied. Admins only.")
    
    query = request.GET.get('q', '')
    pending_trails = Trail.objects.filter(approval_status='Pending')
    
    if query:
        pending_trails = pending_trails.filter(name__icontains=query)

    return render(request, 'app/adminLanding.html', {
        'pending_trails': pending_trails,
        'query': query,
    })

@login_required
def approve_trail(request, trail_id):
    if request.method == 'POST' and request.user.is_admin:
        trail = get_object_or_404(Trail, pk=trail_id)
        trail.approval_status = 'Approved'
        trail.admin_comments = ''
        trail.save()
    return redirect('admin_landing')

@login_required
def reject_trail(request, trail_id):
    if not request.user.is_admin:
        return HttpResponseForbidden("Only admins can reject trails.")

    trail = get_object_or_404(Trail, pk=trail_id)

    if request.method == 'POST':
        reason = request.POST.get('reason', '').strip()
        if not reason:
            messages.error(request, "Rejection reason is required.")
            return render(request, 'app/rejectTrail.html', {'trail': trail})

        trail.approval_status = 'Rejected'
        trail.admin_comments = reason
        trail.save()
        messages.success(request, "Trail rejected successfully.")
        return redirect('admin_landing')

    return render(request, 'app/rejectTrail.html', {'trail': trail})



@login_required
def delete_trail(request, trail_id):
    if not request.user.is_admin:
        return HttpResponseForbidden()
    trail = get_object_or_404(Trail, pk=trail_id)
    trail.delete()
    return redirect('admin_landing')



def user_register(request):
    if request.method == 'POST':
       
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirmPassword')

        # Basic validation
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, 'app/userRegistration.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return render(request, 'app/userRegistration.html')

        # Create and save user
        user = User(
            email=email,
            password=make_password(password),  # Hash password
            account_status=True,
            is_admin=False,
        )
        user.save()
        messages.success(request, "Account created successfully! Please log in.")
        return redirect('login')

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
    reviews = TrailReview.objects.filter(trail=trail)
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']
    return render(request, 'app/trailDetail.html', {'trail': trail, 'reviews': reviews, 'avg_rating': avg_rating})

def edit_trail(request, trail_id):
    trail = get_object_or_404(Trail, pk=trail_id)

    if request.method == 'POST':
        trail.name = request.POST.get('name')
        trail.location = request.POST.get('location')
        trail.gps_coordinates = request.POST.get('gps')
        trail.start_point = request.POST.get('start_point')
        trail.end_point = request.POST.get('end_point')
        trail.distance = request.POST.get('distance')
        trail.elevation_gain = request.POST.get('elevation')
        trail.difficulty_level = request.POST.get('difficulty')
        trail.trail_type = request.POST.get('trail_type')
        trail.estimated_time = request.POST.get('estimated_time')
        trail.user_notes = request.POST.get('notes')
        trail.trail_conditions = request.POST.getlist('conditions')
        trail.accessibility = request.POST.getlist('accessibility')
        trail.save()

        return redirect('trail_detail',{'trail': trail})

    return render(request, 'app/adminEditTrail.html', {'trail': trail})

@login_required
def add_review(request, trail_id):
  

    if request.method == 'POST':
        rating = request.POST.get('rating')
        review_comment = request.POST.get('review_comment')
        trail = Trail.objects.get(pk=trail_id)
        reviewer_id = request.user
        error = None

        if not rating:
            error = "Please provide your rating."

        if error:
            return render(request, 'app/trailDetail', {
                'error': error,
                'radio_invalid': True
            })
        else:
            TrailReview.objects.create(
                rating = rating,
                comment = review_comment,
                trail = trail,
                reviewer = reviewer_id
            )
        
        return redirect('trail_detail', trail_id=trail.pk)


    return render(request, 'trailDetail.html', {'trail': trail})

@login_required
def submit_trail(request):
    if request.user.is_admin:
        return HttpResponseForbidden("Admins cannot submit trails.")
    if request.method == 'POST':
        name = request.POST.get('trail_name')
        location = request.POST.get('location')
        gps = request.POST.get('gps')
        start = request.POST.get('start_point')
        end = request.POST.get('end_point')
        distance = request.POST.get('distance')
        elevation = request.POST.get('elevation')
        difficulty = request.POST.get('difficulty')
        trail_type = request.POST.get('trail_type')
        time = request.POST.get('estimated_time')
        photo = request.FILES.get('photos')
        notes = request.POST.get('notes')
        trail_conditions = request.POST.getlist('conditions')
        accessibility = request.POST.getlist('accessibility')

        Trail.objects.create(
            name=name,
            location=location,
            gps_coordinates=gps,
            start_point=start,
            end_point=end,
            distance=distance,
            elevation_gain=elevation,
            difficulty_level=difficulty,
            trail_type=trail_type,
            estimated_time=time,
            trail_conditions=trail_conditions,
            accessibility=accessibility,
            photo=photo ,
            user_notes=notes,
            submitted_by=request.user,
            approval_status='Pending'
        )
        messages.success(request, "Trail submitted successfully and is pending approval.")
        return redirect('search_trail')
    else:
        return redirect('add_trail')

