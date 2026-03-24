from django.contrib import admin

# Register your models here.

from .models import Cotizaciones 
from .models import Reservas
from .models import Ventas 

admin.site.register(Cotizaciones)
admin.site.register(Reservas)
admin.site.register(Ventas)