from django.urls import path
from django.conf import settings
from . import views
from django.conf.urls.static import static

urlpatterns = [
   
    path('owner/',views.register_owner),
    path('tenent/',views.register_tenent),
    path('login/',views.tenant_login),
    path('verify/',views.owner_login),
    path('details/<path:email>/', views.get_hostel_step3),
    path('owner_props/', views.get_properties_listing),
    path('tenentbeds/', views.registerbeds),
    path('getbeds/', views.get_tenantsbeds),
    path('owner-admin/', views.owner_admin_list),
    path('owner_data/<path:email>/', views.get_owner_full_details),
    path('owner-status/<path:email>/', views.update_owner_status),
    path('update_request_status/', views.update_status),  # ✅ correct

    path('tenantdetails/<str:email>/', views.tenantdetails),

    path('send_request/', views.send_join_request),
    path('owner_requests/<str:email>/', views.owner_requests),
    path('tenant_notifications/<str:email>/', views.tenant_notifications),
     path('create-issue/', views.create_issue),
    path('owner-issues/', views.owner_issues),
    path('tenant-issues/<path:email>/', views.tenant_issues),
    path('update-issue-status/<int:issue_id>/', views.update_issue_status),
    path('update-issue-comment/<int:issue_id>/', views.update_issue_comment),
    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)