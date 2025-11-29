from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from .forms import CustomerUserCreationForm,ProfileUpdateForm,MovieForm,MovieUpdate
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from .models import Movie
from django.http import HttpResponse
from django.core.paginator import Paginator
from django.db.models import Q


def register_view(request):
    if request.method == "POST":
        form = CustomerUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.first_name = form.cleaned_data['first_name']
            user.last_name = form.cleaned_data['last_name']
            user.email = form.cleaned_data['email']
            user.save()
            return redirect('login')
    else:
        form = CustomerUserCreationForm()
    return render(request, 'register.html', {'form':form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data = request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form':form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def home_view(request):
    movies = Movie.objects.all()
    query = request.GET.get('q')
    if query:
        movies = movies.filter(
            Q(title__icontains = query) |
            Q(actors__icontains = query) |
            Q(category__icontains = query) |
            Q(description__icontains = query)
            )
    paginator = Paginator(movies,10)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'home.html',{'movies':movies,'page_obj':page_obj, 'query':query})


def edit_profile(request):
    if request.method == 'POST':
        profile_form = ProfileUpdateForm(request.POST, instance=request.user)
        password_form = PasswordChangeForm(request.user, request.POST)
        if profile_form.is_valid() and password_form.is_valid():
            profile_form.save()
            user = password_form.save()
            update_session_auth_hash(request,user)
            return redirect('home')

        if profile_form.is_valid() and not password_form.is_valid():
            profile_form.save()
            return redirect('home')    

        if password_form.is_valid() and not profile_form.is_valid():
            user = password_form.save()
            update_session_auth_hash(request, user)
            return redirect('home') 
    else:
        profile_form = ProfileUpdateForm(instance=request.user)
        password_form = PasswordChangeForm(request.user)
    return render(request, 'edit_profile.html', {
        'profile_form': profile_form,
        'password_form': password_form})


def add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            movie = form.save(commit=False)
            movie.owner = request.user
            movie.save()
            return redirect('home')
    else:
        form = MovieForm()
    return render(request, 'add_movie.html', {'form':form})

def delete_movie(request,id):
    movie = get_object_or_404(Movie,id=id)
    if not request.user.is_superuser:
        return HttpResponse("You do not have permission to delete this movie.")
    if request.method == 'POST':
        movie.delete()
        return redirect('home')
    return render(request, 'confirm_delete.html',{'movie':movie})

def update_movie(request,id):
    movie = get_object_or_404(Movie,id=id)
    if not request.user.is_superuser:
        return HttpResponse("You do not have permission to edit this movie.")
    if request.method == 'POST':
        form = MovieUpdate(request.POST, request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MovieUpdate(instance=movie)
    return render(request, 'movie_update.html',{'form':form})


