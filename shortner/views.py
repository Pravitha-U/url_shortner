from django.shortcuts import render, redirect
from .models import ShortURL
import random, string

def home(request):
    short_url = None
    if request.method == "POST":
        url = request.POST.get("url")
        short_code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
        ShortURL.objects.create(original_url=url, short_code=short_code)
        short_url = request.build_absolute_uri('/') + short_code

    urls = ShortURL.objects.all().order_by('-id')[:5]  # Last 5 shortened URLs
    return render(request, "shortner/home.html", {"short_url": short_url, "urls": urls})

def redirect_url(request, code):
    try:
        url_obj = ShortURL.objects.get(short_code=code)
        return redirect(url_obj.original_url)
    except ShortURL.DoesNotExist:
        return render(request, "error.html", {"message": "Invalid URL"})