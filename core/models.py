import re

from django.db import models


def extract_yt_id(value):
    """Return a YouTube video ID from a URL or a raw ID."""
    if not value:
        return ''
    value = value.strip()
    for pattern in (
        r'youtu\.be/([a-zA-Z0-9_-]{11})',
        r'[?&]v=([a-zA-Z0-9_-]{11})',
        r'embed/([a-zA-Z0-9_-]{11})',
        r'shorts/([a-zA-Z0-9_-]{11})',
    ):
        match = re.search(pattern, value)
        if match:
            return match.group(1)
    if re.fullmatch(r'[a-zA-Z0-9_-]{11}', value):
        return value
    return value


class News(models.Model):
    title = models.CharField(max_length=255)
    excerpt = models.TextField()
    body = models.TextField()
    tag = models.CharField(max_length=80, blank=True)
    tag_color = models.CharField(max_length=20, default='#16803C')
    source = models.CharField(max_length=120, blank=True)
    date = models.CharField(max_length=60, blank=True)
    province = models.CharField(max_length=80, blank=True)
    read_time = models.CharField(max_length=40, default='3 min read')
    image = models.FileField(upload_to='news/', blank=True, null=True)
    link_url = models.CharField(max_length=400, blank=True)
    link_label = models.CharField(max_length=80, default='Read More', blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'news'
        ordering = ['-id']

    def __str__(self):
        return self.title

    @property
    def image_url(self):
        return self.image.url if self.image else ''

    @property
    def paragraphs(self):
        return [line for line in (self.body or '').split('\n') if line.strip()]


class Video(models.Model):
    yt_id = models.CharField('YouTube URL or ID', max_length=255)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=80, blank=True)
    duration = models.CharField(max_length=20, blank=True)
    views = models.CharField(max_length=30, blank=True, default='0')
    date = models.CharField(max_length=60, blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.yt_id = extract_yt_id(self.yt_id)
        super().save(*args, **kwargs)

    @property
    def thumb_url(self):
        return f'https://img.youtube.com/vi/{self.yt_id}/hqdefault.jpg'


class Scholarship(models.Model):
    STATUS_CHOICES = [('Open', 'Open'), ('Coming Soon', 'Coming Soon'), ('Closed', 'Closed')]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    eligibility = models.TextField(blank=True)
    provider = models.CharField(max_length=160)
    country = models.CharField(max_length=80, blank=True, default='Rwanda')
    deadline = models.CharField(max_length=80)
    level = models.CharField(max_length=80, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Open')
    amount = models.CharField(max_length=120, blank=True)
    apply_url = models.CharField(max_length=400, blank=True)
    image = models.FileField(upload_to='scholarships/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return self.title

    @property
    def image_url(self):
        return self.image.url if self.image else ''


class Resource(models.Model):
    title = models.CharField(max_length=255)
    desc = models.TextField('description')
    category = models.CharField(max_length=80, blank=True, default='General')
    icon = models.CharField(max_length=16, default='📖', blank=True)
    count = models.CharField(max_length=80, blank=True)
    color = models.CharField(max_length=20, default='#16803C', blank=True)
    color_pale = models.CharField(max_length=20, default='#dcfce7', blank=True)
    pdf_file = models.FileField('PDF file', upload_to='resources/', blank=True, null=True)
    pdf_url = models.CharField('External PDF URL', max_length=400, blank=True)
    cover_image = models.FileField(upload_to='resources/covers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return self.title

    @property
    def pdf_href(self):
        if self.pdf_file:
            return self.pdf_file.url
        return self.pdf_url or ''

    @property
    def cover_url(self):
        return self.cover_image.url if self.cover_image else ''


class GalleryItem(models.Model):
    label = models.CharField(max_length=160)
    caption = models.CharField(max_length=255, blank=True)
    span = models.PositiveSmallIntegerField(default=1, choices=[(1, '1 column'), (2, '2 columns')])
    image = models.FileField(upload_to='gallery/', blank=True, null=True)
    bg = models.CharField(
        max_length=255,
        default='linear-gradient(135deg,#16803C,#22c55e)',
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'gallery'
        ordering = ['id']

    def __str__(self):
        return self.label

    @property
    def image_url(self):
        return self.image.url if self.image else ''


class TeamMember(models.Model):
    name = models.CharField(max_length=160)
    role = models.CharField(max_length=160)
    bio = models.TextField()
    image = models.FileField(upload_to='team/', blank=True, null=True)
    grad = models.CharField(
        max_length=255,
        default='linear-gradient(135deg,#16803C,#1d4ed8)',
        blank=True,
    )
    email = models.EmailField(blank=True)
    twitter = models.CharField(max_length=300, blank=True)
    linkedin = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'team'
        ordering = ['id']

    def __str__(self):
        return self.name

    @property
    def image_url(self):
        return self.image.url if self.image else ''


class Subscriber(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'subscribers'
        ordering = ['-id']

    def __str__(self):
        return self.email


class Contact(models.Model):
    name = models.CharField(max_length=160)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    subject = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return f'{self.name} — {self.subject or "Message"}'


class SiteStats(models.Model):
    subscribers = models.CharField(max_length=30, default='10,400')
    videos = models.CharField(max_length=30, default='527')
    provinces = models.PositiveIntegerField(default=5)
    schools = models.PositiveIntegerField(default=680)
    scholarships = models.PositiveIntegerField(default=94)

    class Meta:
        db_table = 'stats'
        verbose_name = 'site stats'
        verbose_name_plural = 'site stats'

    def __str__(self):
        return 'Site statistics'
