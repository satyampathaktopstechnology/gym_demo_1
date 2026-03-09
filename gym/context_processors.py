from .models import MemberProfile

def membership_status(request):

    member = None

    if request.user.is_authenticated:
        member = MemberProfile.objects.filter(user=request.user).first()

    return {'member': member}