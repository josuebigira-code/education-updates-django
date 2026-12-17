from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .forms import (
    GalleryItemForm,
    NewsForm,
    ResourceForm,
    ScholarshipForm,
    SiteStatsForm,
    TeamMemberForm,
    VideoForm,
)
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

TYPES = {
    'news': {
        'model': News,
        'form': NewsForm,
        'title': 'News Articles',
        'singular': 'Article',
        'icon': '📰',
        'desc': 'Full CRUD — title, image, excerpt, body, tag, province, date, featured, apply link',
        'add_label': 'New Article',
        'table_head': ['Cover', 'Article', 'Tag', 'Date', 'Featured'],
    },
    'videos': {
        'model': Video,
        'form': VideoForm,
        'title': 'Videos',
        'singular': 'Video',
        'icon': '🎥',
        'desc': 'YouTube URL auto-extracts the ID — supports youtube.com/watch?v= and youtu.be/ formats',
        'add_label': 'New Video',
        'table_head': ['Thumbnail', 'Video', 'Category', 'Duration', 'Views', 'Featured'],
    },
    'scholarships': {
        'model': Scholarship,
        'form': ScholarshipForm,
        'title': 'Scholarships',
        'singular': 'Scholarship',
        'icon': '🎓',
        'desc': 'With thumbnail, eligibility, amount, apply URL, country and level filters',
        'add_label': 'New Scholarship',
        'table_head': ['Thumbnail', 'Scholarship', 'Provider', 'Deadline', 'Status', 'Amount'],
    },
    'resources': {
        'model': Resource,
        'form': ResourceForm,
        'title': 'Resources',
        'singular': 'Resource',
        'icon': '📖',
        'desc': 'PDF upload support — upload files for the built-in viewer and download',
        'add_label': 'New Resource',
        'table_head': ['Icon', 'Title', 'Category', 'Count', 'PDF'],
    },
    'gallery': {
        'model': GalleryItem,
        'form': GalleryItemForm,
        'title': 'Gallery',
        'singular': 'Gallery Item',
        'icon': '🖼',
        'desc': 'Upload photos — captions, column span, lightbox view on the public site',
        'add_label': 'New Item',
        'table_head': ['Preview', 'Label', 'Span', 'Caption'],
    },
    'team': {
        'model': TeamMember,
        'form': TeamMemberForm,
        'title': 'Team Members',
        'singular': 'Team Member',
        'icon': '👥',
        'desc': 'Photo, name, role, bio, and social links for each team member',
        'add_label': 'New Member',
        'table_head': ['Photo', 'Name', 'Role', 'Bio'],
    },
}


class CMSLoginView(LoginView):
    template_name = 'cms/login.html'
    redirect_authenticated_user = True


class CMSLogoutView(LogoutView):
    next_page = 'home'


def _get_type(kind):
    if kind not in TYPES:
        raise Http404('Unknown content type')
    return TYPES[kind]


@login_required
def dashboard(request):
    counts = {
        'news': News.objects.count(),
        'videos': Video.objects.count(),
        'scholarships': Scholarship.objects.count(),
        'resources': Resource.objects.count(),
        'gallery': GalleryItem.objects.count(),
        'team': TeamMember.objects.count(),
        'contacts': Contact.objects.count(),
        'subscribers': Subscriber.objects.count(),
    }
    unread = Contact.objects.filter(is_read=False).count()
    return render(request, 'cms/dashboard.html', {
        'counts': counts,
        'unread': unread,
        'recent_contacts': Contact.objects.all()[:5],
        'section': 'dashboard',
    })


@login_required
def content_list(request, kind):
    conf = _get_type(kind)
    items = conf['model'].objects.all()
    return render(request, 'cms/list.html', {
        'kind': kind,
        'conf': conf,
        'items': items,
        'section': kind,
        'add_url': reverse('cms_create', args=[kind]),
    })


@login_required
def content_create(request, kind):
    conf = _get_type(kind)
    if request.method == 'POST':
        form = conf['form'](request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f'{conf["singular"]} saved.')
            return redirect('cms_list', kind=kind)
    else:
        form = conf['form']()
    return render(request, 'cms/form.html', {
        'kind': kind,
        'conf': conf,
        'form': form,
        'obj': None,
        'section': kind,
        'title': f'New {conf["singular"]}',
        'cancel_url': reverse('cms_list', args=[kind]),
    })


@login_required
def content_edit(request, kind, pk):
    conf = _get_type(kind)
    obj = get_object_or_404(conf['model'], pk=pk)
    if request.method == 'POST':
        form = conf['form'](request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, f'{conf["singular"]} updated.')
            return redirect('cms_list', kind=kind)
    else:
        form = conf['form'](instance=obj)
    return render(request, 'cms/form.html', {
        'kind': kind,
        'conf': conf,
        'form': form,
        'obj': obj,
        'section': kind,
        'title': f'Edit {conf["singular"]}',
        'cancel_url': reverse('cms_list', args=[kind]),
    })


@login_required
@require_POST
def content_delete(request, kind, pk):
    conf = _get_type(kind)
    obj = get_object_or_404(conf['model'], pk=pk)
    obj.delete()
    messages.success(request, f'{conf["singular"]} deleted.')
    return redirect('cms_list', kind=kind)


@login_required
def contacts(request):
    items = Contact.objects.all()
    unread_filter = request.GET.get('filter')
    if unread_filter == 'unread':
        items = items.filter(is_read=False)
    return render(request, 'cms/contacts.html', {
        'items': items,
        'section': 'contacts',
        'unread_only': unread_filter == 'unread',
    })


@login_required
def contact_detail(request, pk):
    item = get_object_or_404(Contact, pk=pk)
    if not item.is_read:
        item.is_read = True
        item.save(update_fields=['is_read'])
    return render(request, 'cms/contact_detail.html', {
        'item': item,
        'section': 'contacts',
    })


@login_required
@require_POST
def contact_delete(request, pk):
    item = get_object_or_404(Contact, pk=pk)
    item.delete()
    messages.success(request, 'Message deleted.')
    return redirect('cms_contacts')


@login_required
def subscribers(request):
    items = Subscriber.objects.all()
    return render(request, 'cms/subscribers.html', {
        'items': items,
        'section': 'subscribers',
    })


@login_required
@require_POST
def subscriber_delete(request, pk):
    item = get_object_or_404(Subscriber, pk=pk)
    item.delete()
    messages.success(request, 'Subscriber removed.')
    return redirect('cms_subscribers')


@login_required
def stats(request):
    instance = SiteStats.objects.first()
    if request.method == 'POST':
        form = SiteStatsForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Stats updated.')
            return redirect('cms_stats')
    else:
        form = SiteStatsForm(instance=instance)
    return render(request, 'cms/stats.html', {
        'form': form,
        'section': 'stats',
    })
