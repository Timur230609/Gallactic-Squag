import requests
from django.urls import reverse
from rest_framework import status
from django.contrib import messages
from .serializers import PostSerializer  
from rest_framework.views import APIView
from .forms import CommentForm, ContactForm 
from django.http import HttpResponseRedirect
from rest_framework.response import Response
from hitcount.views import HitCountDetailView
from .models import Contact, Team, Post, Comment, BlogPost, Blog, Sponsor
from django.shortcuts import render, get_object_or_404, redirect

class PostList(APIView):
    def get(self, request):
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


TELEGRAM_BOT_TOKEN = "8199864701:AAHUWxSWpeEfF6cVZqfuwJYcpNTbOiUoY2E"
TELEGRAM_CHAT_ID = 7776081021

def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        # Bazaga saqlash
        Contact.objects.create(name=name, email=email, message=message)

        # Telegramga yuborish
        text = f"📩 Yangi xabar!\n\n👤 Ism: {name}\n📧 Email: {email}\n💬 Xabar: {message}"
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        params = {
            "chat_id": TELEGRAM_CHAT_ID,
            "text": text
        }
        requests.get(url, params=params)

        # Foydalanuvchiga bildirish
        messages.success(request, "✅ Xabaringiz yuborildi!")
        return redirect("home-page")  
    
    return render(request, "contact.html")
def index_view(request):
    blogs = BlogPost.objects.all()
    return render(request, 'index.html', {'blogs': blogs})



def about_view(request):
    team_members = Team.objects.all()
    sponsors = Sponsor.objects.all()
    return render(request, 'about.html', {
        'team_members': team_members,
        'sponsors': sponsors
    })
def blog_view(request):
    blogs = Blog.objects.all()
    return render(request, 'blog.html', {'blogs': blogs})

def blog_detail_view(request, slug):
    blog = get_object_or_404(Blog, slug=slug)
    message = blog.comments.filter(is_active=True)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            new_comment = form.save(commit=False)
            new_comment.blog = blog
            new_comment.is_active = True  # Bu juda muhim!
            new_comment.save()
            return redirect('blog_detail', slug=blog.slug)
    else:
        form = CommentForm()

    context = {
        'blog': blog,
        'comments': message,
        'form': form,
    }
    return render(request, 'blog_detail.html', context)


def team_view(request):
    team_members = Team.objects.all()
    return render(request, 'team.html', {'team_members': team_members})


def team_detail_view(request, slug):
    member = get_object_or_404(Team, slug=slug)
    return render(request, 'team-details.html', {'member': member})

class BlogDetailView(HitCountDetailView):
    model = BlogPost
    count_hit = True
    context_object_name = 'blog'
    template_name = 'publication.html'
    slug_field = 'slug'


def sponsor_view(request):
    sponsors = Sponsor.objects.all()
    return render(request, 'sponsors.html', {'sponsors': sponsors})

def yaratuvchi_view(request):
    return render(request, 'yaratuvchi.html')
