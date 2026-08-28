from django.contrib import admin
from django.contrib.auth.views import LoginView
from django.urls import path, include
from accounts.forms import LoginForm
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = 'CodeAlpha Shop — Denzel Mthunzi Mnyanda'
admin.site.site_title = 'CodeAlpha Shop | Denzel Mthunzi Mnyanda'
admin.site.index_title = 'Store management — Denzel Mthunzi Mnyanda'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cart/', include('cart.urls', namespace='cart')),
    path('orders/', include('orders.urls', namespace='orders')),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('accounts/login/', LoginView.as_view(authentication_form=LoginForm), name='login'),
    path('accounts/', include('django.contrib.auth.urls')),  # logout, password reset, etc.
    path('', include('shop.urls', namespace='shop')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
