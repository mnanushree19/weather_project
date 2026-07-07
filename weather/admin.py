from django.contrib import admin
from.models import searchHistory

admin.site.register(searchHistory)

class searchHistoryAdmin(admin.ModelAdmin):
    list_display = ('city', 'search_date')
    list_filter = ('search_date',)
    search_fields = ('city',)
