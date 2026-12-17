from django.urls import path

from . import cms_views

urlpatterns = [
    path('login/', cms_views.CMSLoginView.as_view(), name='cms_login'),
    path('logout/', cms_views.CMSLogoutView.as_view(), name='cms_logout'),
    path('', cms_views.dashboard, name='cms_dashboard'),

    path('contacts/', cms_views.contacts, name='cms_contacts'),
    path('contacts/<int:pk>/', cms_views.contact_detail, name='cms_contact_detail'),
    path('contacts/<int:pk>/delete/', cms_views.contact_delete, name='cms_contact_delete'),

    path('subscribers/', cms_views.subscribers, name='cms_subscribers'),
    path('subscribers/<int:pk>/delete/', cms_views.subscriber_delete, name='cms_subscriber_delete'),

    path('stats/', cms_views.stats, name='cms_stats'),

    path('<str:kind>/', cms_views.content_list, name='cms_list'),
    path('<str:kind>/new/', cms_views.content_create, name='cms_create'),
    path('<str:kind>/<int:pk>/edit/', cms_views.content_edit, name='cms_edit'),
    path('<str:kind>/<int:pk>/delete/', cms_views.content_delete, name='cms_delete'),
]
