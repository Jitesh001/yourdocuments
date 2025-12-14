from django.contrib import admin

from .models import Document


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("user", "category", "file", "created")
    list_filter = ("category", "created")
    search_fields = ("user__email", "user__first_name", "user__last_name", "category")
    readonly_fields = ("uuid", "created", "modified")
