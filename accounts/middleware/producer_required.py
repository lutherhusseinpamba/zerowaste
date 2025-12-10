from django.shortcuts import redirect
from django.contrib import messages

def producer_required(get_response):
    def middleware(request):
        if request.path.startswith('/waste/') and request.user.is_authenticated:
            if not hasattr(request.user, 'profile') or request.user.profile.role != 'producer':
                messages.error(request, "Only producers can manage waste listings.")
                return redirect('landing')
        return get_response(request)
    return middleware
