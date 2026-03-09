
from django.contrib import admin
from .models import Membership, Trainer, ClassSchedule, Registration, Contact
from .models import *

admin.site.register(Membership)
admin.site.register(Trainer)
admin.site.register(ClassSchedule)
admin.site.register(Registration)
admin.site.register(Contact)
admin.site.register(Product)
admin.site.register(Payment)

