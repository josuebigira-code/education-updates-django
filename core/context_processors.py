from .models import Contact, GalleryItem, News, Resource, Scholarship, Subscriber, TeamMember, Video


def nav_counts(request):
    if request.path.startswith('/cms/'):
        return {
            'nav_counts': {
                'news': News.objects.count(),
                'videos': Video.objects.count(),
                'scholarships': Scholarship.objects.count(),
                'resources': Resource.objects.count(),
                'gallery': GalleryItem.objects.count(),
                'team': TeamMember.objects.count(),
                'contacts': Contact.objects.count(),
                'subscribers': Subscriber.objects.count(),
            }
        }
    return {}
