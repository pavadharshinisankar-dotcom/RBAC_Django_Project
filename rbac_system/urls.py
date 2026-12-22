
from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Login
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html',
            next_page='/'
        ),
        name='login'
    ),

    # Admin
    path('admin/', admin.site.urls),

    # Core application
    path('', include('core.urls')),

    # User accounts
    path('account/', include('useraccounts.urls')),
]
