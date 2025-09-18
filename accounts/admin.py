from django.contrib import admin
import accounts.models as UserModels


# Register your models here.
admin.site.register(UserModels.User)
