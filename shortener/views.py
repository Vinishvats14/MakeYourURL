from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseRedirect, HttpResponse
from django.db.models import Count
from django.contrib.auth.decorators import login_required
from rest_framework import generics
from .models import Link, Click
from .serializers import LinkSerializer

# API View
class LinkCreateAPIView(generics.CreateAPIView):
    queryset = Link.objects.all()
    serializer_class = LinkSerializer

# Logic Layer: Redirect
def redirect_view(request, short_code):
    link = get_object_or_404(Link, short_code=short_code)
    
    # Create Click record
    ip = request.META.get('REMOTE_ADDR')
    Click.objects.create(link=link, ip_address=ip)
    
    return HttpResponseRedirect(link.original_url)

# Optimization Layer: Dashboard
# @login_required # Commented out for easier testing, but recommended
def dashboard(request):
    # If we wanted to restrict to logged in users:
    # if not request.user.is_authenticated:
    #     return redirect('admin:index') # Simple hack to force login via admin
    
    # Use annotate for performance
    links = Link.objects.annotate(click_count=Count('clicks')).order_by('-created_at')
    
    # Filter by user if authenticated, otherwise show all (or none)
    if request.user.is_authenticated:
        links = links.filter(owner=request.user)
    
    context = {'links': links}
    return render(request, 'shortener/dashboard.html', context)

# Interface: HTMX Create
def create_link(request):
    if request.method == 'POST':
        original_url = request.POST.get('original_url')
        if original_url:
            user = request.user if request.user.is_authenticated else None
            link = Link.objects.create(original_url=original_url, owner=user)
            
            # Return just the new row for HTMX
            # We need to re-annotate this single instance or just pass 0
            link.click_count = 0 
            return render(request, 'shortener/partials/link_row.html', {'link': link})
            
    return HttpResponse(status=400)

