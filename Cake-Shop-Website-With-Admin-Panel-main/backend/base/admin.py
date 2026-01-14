from django.contrib import admin
from .models import Board, Cake, Design, Design_Cakes, Template_Design

# Register your models here.

admin.site.register(Board)
admin.site.register(Cake)
admin.site.register(Design)
admin.site.register(Design_Cakes)
admin.site.register(Template_Design)
