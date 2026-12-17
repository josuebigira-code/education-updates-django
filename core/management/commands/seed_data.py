import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from core.models import (
    GalleryItem,
    News,
    Resource,
    Scholarship,
    SiteStats,
    TeamMember,
    Video,
)

NEWS = [
    {
        'title': 'National Scholarship Programme 2026: Applications Now Open',
        'excerpt': 'The Government of Rwanda has opened applications for the National Scholarship Programme targeting students in all 30 districts, with special focus on Kivu region. Over 5,000 scholarships available.',
        'body': "The Government of Rwanda launched the National Scholarship Programme 2026 covering all 30 districts.\n\nEligibility: Rwandan nationals, aged 18–30, with a minimum grade of B+ at S6 level.\n\nSpecial quotas have been reserved for students from the Kivu region and other underserved areas. The scholarship covers full tuition, accommodation, and a monthly stipend of RWF 80,000.\n\nTo apply, visit the REB portal at www.reb.rw or visit your nearest district education office.",
        'tag': 'Scholarship', 'tag_color': '#16803C', 'date': 'May 2026',
        'source': 'Ministry of Education', 'province': 'All Provinces', 'featured': True,
        'read_time': '4 min read', 'link_url': 'https://www.reb.rw', 'link_label': 'Apply Here',
    },
    {
        'title': 'National Examination Timetable 2026 Released by Rwanda Education Board',
        'excerpt': 'The Rwanda Education Board has released the official examination calendar for P6, S3, and S6 students nationwide.',
        'body': "REB has published the 2026 national exam schedule:\n\n• P6 National Exams: September 8–12, 2026\n• S3 National Exams: October 6–10, 2026\n• S6 National Exams: November 3–14, 2026\n\nAll schools should download the official timetable from the REB website.",
        'tag': 'Exams', 'tag_color': '#1d4ed8', 'date': 'April 2026',
        'source': 'REB', 'province': 'All Provinces', 'read_time': '3 min read',
        'link_url': 'https://www.reb.rw', 'link_label': 'Download Timetable',
    },
    {
        'title': 'UR Announces New Engineering and Agriculture Programmes for 2026/27',
        'excerpt': 'University of Rwanda opens intake for new degree programmes across six colleges, with partial scholarships available.',
        'body': "The University of Rwanda has announced six new degree programmes for the 2026/27 intake:\n\n1. BSc. Renewable Energy Engineering\n2. BSc. Smart Agriculture\n3. BSc. Data Science\n4. BEd. Special Needs Education\n5. BSc. Biomedical Engineering\n6. LLB. International Law\n\nPartial scholarships available for students with B+ and above. Application deadline: June 30, 2026.",
        'tag': 'University', 'tag_color': '#7c3aed', 'date': 'April 2026',
        'source': 'University of Rwanda', 'province': 'Kigali', 'read_time': '5 min read',
        'link_url': 'https://www.ur.ac.rw', 'link_label': 'Apply Now',
    },
    {
        'title': 'Rwanda Expands One Laptop Per Child Initiative to Eastern Province',
        'excerpt': 'New digital learning rollout reaches 150 more schools in Eastern and Northern provinces — 45,000 students benefit.',
        'body': "The Government of Rwanda, through MINEDUC, has extended the One Laptop Per Child initiative to 150 additional schools in Eastern and Northern provinces.\n\nOver 45,000 students will benefit. The initiative now covers 680 schools nationwide.",
        'tag': 'Policy', 'tag_color': '#ea580c', 'date': 'March 2026',
        'source': 'MINEDUC', 'province': 'Eastern Province', 'read_time': '3 min read',
        'link_label': 'Read More',
    },
    {
        'title': 'African Development Bank Scholarships 2026: Call for Applications',
        'excerpt': 'AfDB has opened its prestigious scholarship programme. Rwandan students are strongly encouraged to apply before June 15.',
        'body': "The African Development Bank (AfDB) has opened applications for its 2026 scholarship programme.\n\nEligibility:\n• Must be a citizen of an AfDB member country\n• Under 40 years of age\n• Minimum Bachelor's degree with upper second class honours\n\nDeadline: June 15, 2026.\nApply at: www.afdb.org/scholarships",
        'tag': 'International', 'tag_color': '#dc2626', 'date': 'February 2026',
        'source': 'MINAFFET', 'province': 'All Provinces', 'read_time': '4 min read',
        'link_url': 'https://www.afdb.org/scholarships', 'link_label': 'Apply Here',
    },
    {
        'title': 'New Secondary Schools to Open in Western Province This September',
        'excerpt': 'Three new government-aided secondary schools will open in Nyamasheke, Rusizi, and Rubavu Districts.',
        'body': "Western Province will welcome three new government-aided secondary schools:\n\n• GS Nyamasheke Centre — Nyamasheke District\n• GS Rusizi II — Rusizi District\n• GS Rubavu Tech — Rubavu District (technical focus)",
        'tag': 'Kivu', 'tag_color': '#0d9488', 'date': 'March 2026',
        'source': 'Western Province', 'province': 'Western Province', 'read_time': '3 min read',
        'link_label': 'Read More',
    },
]

VIDEOS = [
    {'yt_id': 'dQw4w9WgXcQ', 'title': 'National Scholarship 2026: Full Application Guide', 'duration': '18:42', 'views': '24K', 'date': 'May 2026', 'category': 'Scholarships', 'featured': True, 'description': 'Complete step-by-step guide to applying for the 2026 National Scholarship Programme in Rwanda. Covers eligibility, documents, deadlines, and tips.'},
    {'yt_id': 'dQw4w9WgXcQ', 'title': 'S6 Exam Preparation: Top Study Strategies', 'duration': '22:15', 'views': '31K', 'date': 'April 2026', 'category': 'Exams', 'featured': True, 'description': 'Proven study techniques and time management strategies to help S6 students excel in national exams.'},
    {'yt_id': 'dQw4w9WgXcQ', 'title': 'University of Rwanda Admissions 2026 Guide', 'duration': '15:30', 'views': '18K', 'date': 'April 2026', 'category': 'University', 'featured': True, 'description': 'Everything you need to know about applying to the University of Rwanda for the 2026/27 academic year.'},
    {'yt_id': 'dQw4w9WgXcQ', 'title': 'How to Apply for AfDB Scholarship Step by Step', 'duration': '25:00', 'views': '12K', 'date': 'March 2026', 'category': 'Scholarships', 'featured': True, 'description': 'Detailed walkthrough of the African Development Bank scholarship application process for Rwandan students.'},
    {'yt_id': 'dQw4w9WgXcQ', 'title': 'P6 Math Past Papers 2020–2025: Full Solutions', 'duration': '45:00', 'views': '52K', 'date': 'March 2026', 'category': 'Exams', 'featured': True, 'description': 'Full worked solutions for P6 national math past papers from 2020 to 2025.'},
    {'yt_id': 'dQw4w9WgXcQ', 'title': 'Careers in ICT Rwanda: Opportunities & Pathways', 'duration': '19:20', 'views': '9K', 'date': 'February 2026', 'category': 'Careers', 'featured': True, 'description': 'Explore career paths in ICT across Rwanda — from software development to cybersecurity and digital marketing.'},
]

SCHOLARSHIPS = [
    {'title': 'Government of Rwanda Scholarships 2026', 'provider': 'MINEDUC', 'deadline': 'July 31, 2026', 'level': 'University', 'status': 'Open', 'amount': 'Full scholarship', 'country': 'Rwanda', 'description': 'Covers tuition, accommodation, and monthly stipend of RWF 80,000. Open to all Rwandan nationals with B+ and above.', 'eligibility': 'Rwandan nationals aged 18–30 with S6 certificate, minimum grade B+.', 'apply_url': 'https://www.reb.rw'},
    {'title': 'African Development Bank Scholarship', 'provider': 'AfDB', 'deadline': 'June 15, 2026', 'level': 'Postgraduate', 'status': 'Open', 'amount': 'Full + stipend', 'country': 'Pan-Africa', 'description': "Full master's degree scholarship at top African and international universities. For AfDB member country citizens under 40.", 'eligibility': "Citizen of AfDB member country, under 40, Bachelor's with upper second class honours.", 'apply_url': 'https://www.afdb.org/scholarships'},
    {'title': 'Mastercard Foundation Scholars Program', 'provider': 'University of Rwanda', 'deadline': 'August 1, 2026', 'level': 'University', 'status': 'Open', 'amount': 'Full scholarship', 'country': 'Rwanda', 'description': 'Full scholarship including tuition, housing, meals, and a leadership development programme at UR.', 'eligibility': 'Rwandan nationals from underserved communities with academic excellence.', 'apply_url': 'https://ur.ac.rw'},
    {'title': 'Commonwealth Scholarship 2026', 'provider': 'CSC UK', 'deadline': 'September 30, 2026', 'level': 'Postgraduate', 'status': 'Coming Soon', 'amount': 'Full + flights', 'country': 'United Kingdom', 'description': 'Full funding for Rwandan students to pursue postgraduate study at UK universities — tuition, flights, and living costs.', 'eligibility': 'Rwandan citizen, first degree, commitment to development on return.', 'apply_url': 'https://www.cscuk.fcdo.gov.uk'},
    {'title': 'Chinese Government Scholarship (CSC)', 'provider': 'Embassy of China', 'deadline': 'March 2027', 'level': 'University / PG', 'status': 'Closed', 'amount': 'Full scholarship', 'country': 'China', 'description': 'Full scholarship for study at Chinese universities at both undergraduate and postgraduate level.', 'eligibility': 'Age limit and academic requirements vary by programme level.', 'apply_url': 'https://www.campuschina.org'},
    {'title': 'UR Kigali Innovation City Grant', 'provider': 'UR / RDB', 'deadline': 'October 15, 2026', 'level': 'University', 'status': 'Open', 'amount': 'Partial + internship', 'country': 'Rwanda', 'description': 'Partial scholarship plus guaranteed internship at Kigali Innovation City for STEM students.', 'eligibility': 'UR STEM students with GPA 3.5+ and demonstrated interest in innovation.', 'apply_url': 'https://kic.rw'},
]

RESOURCES = [
    {'icon': '📖', 'color': '#16803C', 'color_pale': '#dcfce7', 'title': 'Past Exam Papers', 'category': 'Exams', 'desc': 'P6, S3, and S6 national exam past papers from REB — practice, solve, and prepare with full marking schemes.', 'count': '120+ papers'},
    {'icon': '🏫', 'color': '#1d4ed8', 'color_pale': '#dbeafe', 'title': 'School Directory', 'category': 'Directory', 'desc': 'Find schools across Rwanda including contacts, GPS locations, enrolment stats, and national performance rankings.', 'count': '1,200+ schools'},
    {'icon': '📅', 'color': '#ea580c', 'color_pale': '#ffedd5', 'title': 'Academic Calendar 2026', 'category': 'Calendar', 'desc': 'Official term dates, exam schedules, and holiday calendar for all Rwandan schools — 2026 edition.', 'count': '2026–2027'},
    {'icon': '🌍', 'color': '#7c3aed', 'color_pale': '#ede9fe', 'title': 'Study Abroad Guide', 'category': 'Guide', 'desc': 'Step-by-step guides for Rwandan students applying to universities in the UK, USA, China, and across Africa.', 'count': '30+ destinations'},
    {'icon': '💡', 'color': '#0d9488', 'color_pale': '#ccfbf1', 'title': 'Career Pathways Rwanda', 'category': 'Career', 'desc': "Explore education-to-career pathways aligned with Rwanda's Vision 2050 priority sectors and job market data.", 'count': '25 pathways'},
    {'icon': '🎥', 'color': '#dc2626', 'color_pale': '#fee2e2', 'title': 'YouTube Study Playlists', 'category': 'Video', 'desc': 'Curated playlists by subject: Mathematics, Sciences, English, Kinyarwanda — all levels, free to watch.', 'count': '500+ videos'},
]

GALLERY = [
    {'label': 'Students, Kigali', 'caption': 'Students at morning assembly — Kigali City', 'bg': 'linear-gradient(135deg,#16803C,#22c55e,#3b82f6)', 'span': 2},
    {'label': 'Classroom Session', 'caption': 'Teacher-led session, Eastern Province', 'bg': 'linear-gradient(135deg,#1d4ed8,#7c3aed)', 'span': 1},
    {'label': 'Graduation Day', 'caption': 'Graduation ceremony at University of Rwanda', 'bg': 'linear-gradient(135deg,#ea580c,#f59e0b)', 'span': 1},
    {'label': 'Science Lab', 'caption': 'Students in a science lab, Musanze District', 'bg': 'linear-gradient(135deg,#0d9488,#22d3ee)', 'span': 2},
    {'label': 'Community Learning', 'caption': 'Education outreach programme, Southern Province', 'bg': 'linear-gradient(135deg,#7c3aed,#ec4899)', 'span': 1},
    {'label': 'Digital Learning', 'caption': 'Laptop programme participant, Rubavu', 'bg': 'linear-gradient(135deg,#dc2626,#ea580c)', 'span': 1},
]

TEAM = [
    {'name': 'Jean-Pierre Nkurunziza', 'role': 'Founder & Editor-in-Chief', 'bio': "Education journalist and former teacher with 10 years covering Rwanda's education sector. Based in Kigali, committed to making education news accessible to every Rwandan student.", 'grad': 'linear-gradient(135deg,#16803C,#1d4ed8)', 'email': 'jp@eduupdates.rw'},
    {'name': 'Ange Uwimana', 'role': 'Scholarships Coordinator', 'bio': 'Dedicated to tracking and verifying every scholarship opportunity available to Rwandan students — locally and internationally. Helped over 1,000 students find funding opportunities.', 'grad': 'linear-gradient(135deg,#7c3aed,#ec4899)', 'email': 'ange@eduupdates.rw'},
    {'name': 'Eric Habimana', 'role': 'Video Producer & Editor', 'bio': 'Behind the camera and the edit suite — creating the educational video content that has helped thousands of students prepare for exams and discover new opportunities.', 'grad': 'linear-gradient(135deg,#ea580c,#f59e0b)', 'email': 'eric@eduupdates.rw'},
]


class Command(BaseCommand):
    help = 'Load the sample EduUpdates Rwanda content and create the admin user.'

    def handle(self, *args, **options):
        User = get_user_model()
        username = os.environ.get('ADMIN_USERNAME', 'admin')
        password = os.environ.get('ADMIN_PASSWORD', 'eduupdates2026')
        email = os.environ.get('ADMIN_EMAIL', 'admin@eduupdates.rw')
        if not User.objects.filter(username=username).exists():
            User.objects.create_superuser(username, email, password)
            self.stdout.write(self.style.SUCCESS(f'Admin user created: {username}'))
        else:
            self.stdout.write('Admin user already exists.')

        if not SiteStats.objects.exists():
            SiteStats.objects.create(subscribers='10,400', videos='527', provinces=5, schools=680, scholarships=94)

        if not News.objects.exists():
            for row in NEWS:
                News.objects.create(**row)
        if not Video.objects.exists():
            for row in VIDEOS:
                Video.objects.create(**row)
        if not Scholarship.objects.exists():
            for row in SCHOLARSHIPS:
                Scholarship.objects.create(**row)
        if not Resource.objects.exists():
            for row in RESOURCES:
                Resource.objects.create(**row)
        if not GalleryItem.objects.exists():
            for row in GALLERY:
                GalleryItem.objects.create(**row)
        if not TeamMember.objects.exists():
            for row in TEAM:
                TeamMember.objects.create(**row)

        self.stdout.write(self.style.SUCCESS('Sample content loaded.'))
