from django import forms

from .models import (
    Contact,
    GalleryItem,
    News,
    Resource,
    Scholarship,
    SiteStats,
    TeamMember,
    Video,
)


class BaseStyledForm(forms.ModelForm):
    """Add consistent CSS classes and placeholders to every widget."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault('class', 'chk-input')
            else:
                widget.attrs.setdefault('class', 'inp')
            if isinstance(field, forms.CharField) and not isinstance(widget, (forms.Select, forms.Textarea)):
                widget.attrs.setdefault('placeholder', field.label or name)


class NewsForm(BaseStyledForm):
    class Meta:
        model = News
        fields = [
            'title', 'excerpt', 'body', 'tag', 'tag_color', 'source', 'date',
            'province', 'read_time', 'image', 'link_url', 'link_label', 'featured',
        ]
        widgets = {
            'excerpt': forms.Textarea(attrs={'rows': 3}),
            'body': forms.Textarea(attrs={'rows': 8}),
            'tag': forms.Select(choices=[
                ('', 'Select…'),
                ('Scholarship', 'Scholarship'), ('Exams', 'Exams'), ('University', 'University'),
                ('Policy', 'Policy'), ('Kivu', 'Kivu'), ('International', 'International'),
                ('Careers', 'Careers'), ('Technology', 'Technology'), ('TVET', 'TVET'),
                ('General', 'General'),
            ]),
            'province': forms.Select(choices=[
                ('', 'Select…'),
                ('All Provinces', 'All Provinces'), ('Kigali', 'Kigali'),
                ('Eastern Province', 'Eastern Province'), ('Western Province', 'Western Province'),
                ('Northern Province', 'Northern Province'), ('Southern Province', 'Southern Province'),
            ]),
        }
        help_texts = {
            'image': 'Upload a cover image (optional). Leave empty to use a gradient.',
            'tag_color': 'Hex colour used for the tag badge, e.g. #16803C.',
            'date': 'For example: May 2026.',
        }


class VideoForm(BaseStyledForm):
    class Meta:
        model = Video
        fields = ['yt_id', 'title', 'description', 'category', 'duration', 'views', 'date', 'featured']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'category': forms.Select(choices=[
                ('', 'Select…'),
                ('Scholarships', 'Scholarships'), ('Exams', 'Exams'), ('University', 'University'),
                ('Careers', 'Careers'), ('Teacher Training', 'Teacher Training'), ('TVET', 'TVET'),
                ('Technology', 'Technology'), ('General', 'General'),
            ]),
        }
        help_texts = {
            'yt_id': 'Paste a YouTube link (youtube.com/watch?v=… or youtu.be/…) or the 11-character video ID.',
        }


class ScholarshipForm(BaseStyledForm):
    class Meta:
        model = Scholarship
        fields = [
            'title', 'description', 'eligibility', 'provider', 'country', 'deadline',
            'level', 'status', 'amount', 'apply_url', 'image',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'eligibility': forms.Textarea(attrs={'rows': 2}),
            'level': forms.Select(choices=[
                ('', 'Select…'),
                ('Primary', 'Primary'), ('Secondary', 'Secondary'), ('University', 'University'),
                ('Postgraduate', 'Postgraduate'), ('University / PG', 'University / PG'),
                ('TVET', 'TVET'), ('Any Level', 'Any Level'),
            ]),
        }


class ResourceForm(BaseStyledForm):
    class Meta:
        model = Resource
        fields = [
            'icon', 'category', 'title', 'desc', 'count', 'color', 'color_pale',
            'pdf_file', 'pdf_url', 'cover_image',
        ]
        widgets = {
            'desc': forms.Textarea(attrs={'rows': 3}),
            'category': forms.Select(choices=[
                ('', 'Select…'),
                ('Exams', 'Exams'), ('Scholarships', 'Scholarships'), ('Guide', 'Guide'),
                ('Calendar', 'Calendar'), ('Directory', 'Directory'), ('Career', 'Career'),
                ('Video', 'Video'), ('General', 'General'),
            ]),
        }
        labels = {
            'desc': 'Description',
            'pdf_file': 'Upload PDF file',
            'pdf_url': 'External PDF URL',
            'cover_image': 'Cover image',
        }
        help_texts = {
            'pdf_file': 'Upload a PDF document. Shown in the site PDF viewer.',
            'pdf_url': 'Used only when no PDF file is uploaded.',
        }


class GalleryItemForm(BaseStyledForm):
    class Meta:
        model = GalleryItem
        fields = ['label', 'caption', 'span', 'image', 'bg']
        help_texts = {
            'image': 'Upload a photo (optional). Used instead of the gradient background.',
            'bg': 'CSS gradient used when there is no photo, e.g. linear-gradient(135deg,#16803C,#16803C).',
        }


class TeamMemberForm(BaseStyledForm):
    class Meta:
        model = TeamMember
        fields = ['name', 'role', 'bio', 'image', 'grad', 'email', 'twitter', 'linkedin']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }
        help_texts = {
            'grad': 'CSS gradient used when there is no photo, e.g. linear-gradient(135deg,#16803C,#1d4ed8).',
        }


class ContactForm(BaseStyledForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your full name', 'id': 'cf-name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'your@email.com', 'id': 'cf-email'}),
            'phone': forms.TextInput(attrs={'placeholder': '+250 7XX XXX XXX', 'id': 'cf-phone', 'required': False}),
            'subject': forms.Select(attrs={'id': 'cf-subject'}, choices=[
                ('', 'Select a topic…'),
                ('Scholarship Information', 'Scholarship Information'),
                ('Submit a News Story', 'Submit a News Story'),
                ('Partnership Inquiry', 'Partnership Inquiry'),
                ('Resource Submission', 'Resource Submission'),
                ('Technical Issue', 'Technical Issue'),
                ('General Question', 'General Question'),
                ('Other', 'Other'),
            ]),
            'message': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Write your message here…', 'id': 'cf-message'}),
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'phone': 'Phone / WhatsApp (optional)',
            'subject': 'Subject',
            'message': 'Message',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['phone'].required = False
        self.fields['subject'].required = True
        self.fields['name'].widget.attrs['required'] = True
        self.fields['email'].widget.attrs['required'] = True
        self.fields['message'].widget.attrs['required'] = True


class SiteStatsForm(BaseStyledForm):
    class Meta:
        model = SiteStats
        fields = ['subscribers', 'videos', 'provinces', 'schools', 'scholarships']
        labels = {
            'subscribers': 'YouTube Subscribers (e.g. 10,400)',
            'videos': 'Total Videos Published',
            'provinces': 'Provinces Covered',
            'schools': 'Schools Covered',
            'scholarships': 'Scholarships Tracked',
        }
