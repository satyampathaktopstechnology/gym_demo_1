from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.decorators import login_required
from .models import MemberProfile
from django.contrib.auth import logout

from .models import Membership, Trainer, ClassSchedule, Registration
from .forms import RegistrationForm, ContactForm, SignupForm


def home(request):
    memberships = Membership.objects.all()
    return render(request, 'home.html', {'memberships': memberships})


def about(request):
    return render(request, 'about.html')


def trainers(request):
    trainers = Trainer.objects.all()
    return render(request, 'trainers.html', {'trainers': trainers})


def classes(request):
    classes = ClassSchedule.objects.all()
    return render(request, 'classes.html', {'classes': classes})


def membership(request):
    plans = Membership.objects.all()
    return render(request, 'membership.html', {'plans': plans})


@login_required(login_url='login')
def dashboard(request):
    member, created = MemberProfile.objects.get_or_create(user=request.user)

    return render(request, 'dashboard.html', {'member': member})
# Membership Registration
@login_required
def register_membership(request):

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            registration = form.save(commit=False)
            registration.user = request.user
            registration.save()

            return redirect('dashboard')

    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})


# Contact Form
def contact(request):

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('success')

    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})


def success(request):
    return render(request, 'success.html')


# User Signup
def signup(request):

    if request.method == "POST":

        form = SignupForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )

            if user is not None:
                auth_login(request, user)
                return redirect('dashboard')

    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})



def login_view(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')



@login_required
# CREATE
def register(request):

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            reg = form.save(commit=False)
            reg.user = request.user
            reg.save()
            return redirect('success')

    else:
        form = RegistrationForm()

    return render(request,'register.html',{'form':form})


# READ
def registration_list(request):

    registrations = Registration.objects.all()

    return render(request,'registration_list.html',{'registrations':registrations})


# UPDATE
def edit_registration(request,id):

    reg = get_object_or_404(Registration,id=id)

    if request.method == "POST":
        form = RegistrationForm(request.POST,instance=reg)

        if form.is_valid():
            form.save()
            return redirect('registration_list')

    else:
        form = RegistrationForm(instance=reg)

    return render(request,'register.html',{'form':form})


# DELETE
def delete_registration(request,id):

    reg = get_object_or_404(Registration,id=id)
    reg.delete()

    return redirect('registration_list')


def registration_list(request):
    registrations = Registration.objects.all()
    return render(request, 'registration_list.html', {'registrations': registrations})


def logout_view(request):
    logout(request)
    return redirect('home')






def member_status(request):
    if request.user.is_authenticated and not request.user.is_superuser:
        # Check if user has a registration (membership)
        has_membership = Registration.objects.filter(user=request.user).exists()
        return {'has_membership': has_membership}
    return {'has_membership': False}



def home(request):

    member = None

    if request.user.is_authenticated:
        member = MemberProfile.objects.filter(user=request.user).first()

    return render(request, "home.html", {"member": member})