from django.http import JsonResponse
from oauth2_provider.decorators import protected_resource


@protected_resource()
def nextcloud_profile(request):
    resource_owner = request.resource_owner
    member = resource_owner.member
    membergroups = resource_owner.groups.values_list('name', flat=True)
    grouplist = list(membergroups)
    response = JsonResponse({'id': member.id,
                             'unique': f'mag-{member.id}',
                             'email': member.email,
                             'firstName': member.first_name,
                             'lastName': member.last_name,
                             'displayName': member.first_name + " " + member.last_name,
                             'roles': grouplist})
    return response
