import os

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import DocumentUploadForm, LoginForm, SignUpForm
from .models import Document


def landing_page(request):
    """Landing page for non-authenticated users"""
    return render(request, "documents/landing.html")


def home(request):
    """Home page - shows landing if not logged in, else shows upload and file list"""
    if not request.user.is_authenticated:
        return render(request, "documents/landing.html")

    documents = Document.objects.filter(user=request.user).order_by("-created")

    if request.method == "POST":
        form = DocumentUploadForm(request.POST, request.FILES)
        if form.is_valid():
            document = form.save(commit=False)
            document.user = request.user
            document.save()
            messages.success(request, "File uploaded successfully!")
            return redirect("home")
    else:
        form = DocumentUploadForm()

    return render(
        request, "documents/home.html", {"form": form, "documents": documents}
    )


def signup_view(request):
    """User registration"""
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect("home")
    else:
        form = SignUpForm()

    return render(request, "documents/signup.html", {"form": form})


def login_view(request):
    """User login"""
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {user.first_name}!")
                return redirect("home")
            else:
                messages.error(request, "Invalid email or password.")
    else:
        form = LoginForm()

    return render(request, "documents/login.html", {"form": form})


def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("landing")


@login_required
def profile_view(request):
    """User profile page"""
    return render(request, "documents/profile.html", {"user": request.user})


@login_required
def download_document(request, document_id):
    """Download a document"""
    document = get_object_or_404(Document, id=document_id, user=request.user)

    if document.file and os.path.exists(document.file.path):
        file_handle = open(document.file.path, "rb")
        response = FileResponse(
            file_handle,
            as_attachment=True,
            filename=os.path.basename(document.file.name),
        )
        return response
    else:
        raise Http404("File not found")


@login_required
def delete_document(request, document_id):
    """Delete a document"""
    document = get_object_or_404(Document, id=document_id, user=request.user)

    if request.method == "POST":
        # Delete the file from filesystem
        if document.file:
            if os.path.isfile(document.file.path):
                os.remove(document.file.path)
        document.delete()
        messages.success(request, "Document deleted successfully!")
        return redirect("home")

    return redirect("home")
