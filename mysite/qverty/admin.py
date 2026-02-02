from django.contrib import admin

 from django.contrib import admin
 from .models import Question, Choice

 # usage
class ChoiceAdmin(admin.ModelAdmin):
   list_display = ('question', 'choice_text', 'votes')

 admin.site.register(Question)
admin.site.register(Choice, ChoiceAdmin)Register your models here.
