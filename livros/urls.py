from django.urls import path

from . import views

urlpatterns = [

    path('', views.listar_livros, name='listar'),

    path('novo/', views.cadastrar_livro, name='novo'),

    path(
        'delete/<int:id>/',
        views.excluir_livro,
        name='delete'
    ),

]