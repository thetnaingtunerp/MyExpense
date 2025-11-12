from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Category)
admin.site.register(Ledger)
admin.site.register(Tracker)

class LedgerTransferAdmin(admin.ModelAdmin):
    list_display = ('from_ledger', 'to_ledger', 'amount', 'description', 'date', 'user')

admin.site.register(LedgerTransfer, LedgerTransferAdmin)
