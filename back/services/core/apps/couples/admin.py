from django.contrib import admin
from .models.member import Member
from .models.couple import Couple
from .models.invitation import Invitation

admin.site.register(Member)
admin.site.register(Couple)
admin.site.register(Invitation)