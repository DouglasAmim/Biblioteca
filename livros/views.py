from django.shortcuts import render, redirect, get_object_or_404

from .models import Livro

from .forms import LivroForm


def listar_livros(request):

    livros = Livro.objects.all()

    return render(
        request,
        'listar.html',
        {'livros': livros}
    )


def cadastrar_livro(request):

    if request.method == 'POST':

        form = LivroForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('listar')

    else:

        form = LivroForm()

    return render(
        request,
        'cadastrar.html',
        {'form': form}
    )


def excluir_livro(request, id):

    livro = get_object_or_404(
        Livro,
        id=id
    )

    livro.delete()

    return redirect('listar')