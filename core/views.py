from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import CustomUser, HelpRequest, VolunteerApplication, VolunteerTask

def index(request):
    """
    Renders the homepage.
    """
    return render(request, 'index.html')

def sign_view(request):
    """
    Renders the sign-in/registration page and handles basic authentication logic.
    """
    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        if form_type == 'register':
            # --- Registration Logic ---
            full_name = request.POST.get('full_name')
            email = request.POST.get('email')
            password = request.POST.get('password')
            password_confirm = request.POST.get('password_confirm')

            if password != password_confirm:
                messages.error(request, "Пароли не совпадают.")
                return render(request, 'sign.html')

            if CustomUser.objects.filter(email=email).exists():
                messages.error(request, "Пользователь с таким email уже существует.")
                return render(request, 'sign.html')

            # Create new user. By default, assigning them as 'Client' for now.
            try:
                user = CustomUser.objects.create(
                    username=email, # Using email as username
                    email=email,
                    first_name=full_name,
                    role='Client' # Default role for self-registered users
                )
                user.set_password(password)
                user.save()

                # Log the user in immediately after registration
                login(request, user)
                return redirect('client_dashboard')

            except Exception as e:
                messages.error(request, f"Ошибка при регистрации: {str(e)}")
                return render(request, 'sign.html')

        elif form_type == 'login':
            # --- Login Logic ---
            email = request.POST.get('email')
            password = request.POST.get('password')

            user = authenticate(request, username=email, password=password)

            if user is not None:
                login(request, user)
                
                # --- Role-Based Redirection ---
                if user.role == 'Volunteer':
                    return redirect('volunteer_dashboard')
                elif user.role == 'Client':
                    return redirect('client_dashboard')
                elif user.role == 'Admin':
                    return redirect('admin_dashboard')
                else:
                    return redirect('index')
            else:
                messages.error(request, "Неверный email или пароль.")
                return render(request, 'sign.html')

    # GET request
    return render(request, 'sign.html')

# --- Dummy Dashboard Views for Routing ---
def volunteer_dashboard(request):
    return render(request, 'dashboard.html')

@login_required
def client_dashboard(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        address = request.POST.get('address')
        description = request.POST.get('description')

        if category and address and description:
            HelpRequest.objects.create(
                client=request.user,
                category=category,
                address=address,
                description=description,
                status='Pending'
            )
            messages.success(request, "Ваша заявка успешно отправлена!")
            return redirect('client_dashboard')

    help_requests = HelpRequest.objects.filter(client=request.user).order_by('-created_at')
    
    context = {
        'help_requests': help_requests
    }
    return render(request, 'clientdashboard.html', context)

@login_required
def admin_dashboard(request):
    if request.user.role != 'Admin':
        return redirect('index')
        
    context = {
        'completed_tasks': VolunteerTask.objects.filter(status='Completed').count(),
        'pending_requests': HelpRequest.objects.filter(status='Pending').count(),
        'pending_volunteers': VolunteerApplication.objects.filter(status='Pending').count(),
        'total_volunteers': CustomUser.objects.filter(role='Volunteer').count(),
        'total_requests': HelpRequest.objects.count(),
    }
    return render(request, 'admindash.html', context)

@login_required
def admin_clients(request):
    if request.user.role != 'Admin':
        return redirect('index')
    return render(request, 'admincust.html')

@login_required
def admin_volunteers(request):
    if request.user.role != 'Admin':
        return redirect('index')
    return render(request, 'admin_new_volunteers.html')

@login_required
def admin_tasks(request):
    if request.user.role != 'Admin':
        return redirect('index')
    return render(request, 'adminvolon.html')

@login_required
def admin_analytics(request):
    if request.user.role != 'Admin':
        return redirect('index')
    return render(request, 'adminanalys.html')
