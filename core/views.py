from django.contrib import messages
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import (
    Contact,
    GalleryItem,
    News,
    Resource,
    Scholarship,
    SiteStats,
    Subscriber,
    TeamMember,
    Video,
)


def get_stats():
    return SiteStats.objects.first() or SiteStats()


def gallery_payload():
    return [
        {'label': g.label, 'caption': g.caption, 'image': g.image_url, 'bg': g.bg}
        for g in GalleryItem.objects.all()
    ]


def home(request):
    context = {
        'stats': get_stats(),
        'news_list': News.objects.all()[:6],
        'videos': Video.objects.all()[:6],
        'resources': Resource.objects.all()[:6],
        'gallery': GalleryItem.objects.all(),
        'gallery_data': gallery_payload(),
        'active': 'home',
    }
    return render(request, 'core/home.html', context)


def news_list(request):
    tag = request.GET.get('tag', 'All')
    items = News.objects.all()
    if tag and tag != 'All':
        items = items.filter(tag=tag)
    tags = ['All'] + list(
        News.objects.exclude(tag='').values_list('tag', flat=True).distinct()
    )
    return render(request, 'core/news_list.html', {
        'news_list': items,
        'tags': tags,
        'current_tag': tag,
        'active': 'news',
    })


def news_detail(request, pk):
    article = get_object_or_404(News, pk=pk)
    related = News.objects.exclude(pk=pk)[:3]
    return render(request, 'core/news_detail.html', {
        'article': article,
        'related': related,
        'active': 'news',
        'hide_footer': True,
    })


def videos(request):
    category = request.GET.get('category', 'All')
    items = Video.objects.all()
    if category and category != 'All':
        items = items.filter(category=category)
    categories = ['All'] + list(
        Video.objects.exclude(category='').values_list('category', flat=True).distinct()
    )
    return render(request, 'core/videos.html', {
        'videos': items,
        'categories': categories,
        'current_category': category,
        'active': 'videos',
    })


def resources(request):
    category = request.GET.get('category', 'All')
    items = Resource.objects.all()
    if category and category != 'All':
        items = items.filter(category=category)
    categories = ['All'] + list(
        Resource.objects.exclude(category='').values_list('category', flat=True).distinct()
    )
    return render(request, 'core/resources.html', {
        'resources': items,
        'categories': categories,
        'current_category': category,
        'active': 'resources',
    })


def scholarships(request):
    status = request.GET.get('status', 'All')
    country = request.GET.get('country', '')
    level = request.GET.get('level', '')

    items = Scholarship.objects.all()
    if status and status != 'All':
        items = items.filter(status=status)
    if country:
        items = items.filter(country=country)
    if level:
        items = items.filter(level=level)

    countries = list(
        Scholarship.objects.exclude(country='').values_list('country', flat=True).distinct()
    )
    levels = list(
        Scholarship.objects.exclude(level='').values_list('level', flat=True).distinct()
    )
    return render(request, 'core/scholarships.html', {
        'scholarships': items,
        'statuses': ['All', 'Open', 'Coming Soon', 'Closed'],
        'countries': countries,
        'levels': levels,
        'current_status': status,
        'current_country': country,
        'current_level': level,
        'active': 'scholarships',
    })


def gallery(request):
    return render(request, 'core/gallery.html', {
        'gallery': GalleryItem.objects.all(),
        'gallery_data': gallery_payload(),
        'active': 'gallery',
    })


def about(request):
    stats = get_stats()
    return render(request, 'core/about.html', {
        'stats': stats,
        'team': TeamMember.objects.all(),
        'news_count': News.objects.count(),
        'active': 'about',
    })


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message sent successfully! We'll respond within 24 hours.")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {
        'form': form,
        'active': 'contact',
    })


def subscribe(request):
    """Optional newsletter signup endpoint used by any subscribe form."""
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if email:
            Subscriber.objects.get_or_create(email=email)
            messages.success(request, 'You are subscribed.')
    return redirect(request.META.get('HTTP_REFERER', 'home') or 'home')


def news_by_tag_redirect(request):
    raise Http404
