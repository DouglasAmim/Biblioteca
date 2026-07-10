from django.contrib import admin

from .models import Autor
from .models import Categoria
from .models import Livro

admin.site.register(Autor)
admin.site.register(Categoria)
admin.site.register(Livro)