from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Tarefa
from .forms import TarefaForm

@login_required
def lista_tarefas(request):
    tarefas = Tarefa.objects.filter(usuario=request.user)
    return render(request, 'tarefas/lista.html', {'tarefas': tarefas})

@login_required
def nova_tarefa(request):
    if request.method == 'POST':
        form = TarefaForm(request.POST)
        if form.is_valid():
            tarefa = form.save(commit=False)
            tarefa.usuario = request.user
            tarefa.save()
            return redirect('lista_tarefas')
    else:
        form = TarefaForm()
    return render(request, 'tarefas/form.html', {'form': form})

@login_required
def editar_tarefa(request, id):
    tarefa = Tarefa.objects.get(id=id, usuario=request.user)
    form = TarefaForm(request.POST or None, instance=tarefa)
    if form.is_valid():
        form.save()
        return redirect('lista_tarefas')
    return render(request, 'tarefas/form.html', {'form': form})

@login_required
def excluir_tarefa(request, id):
    tarefa = Tarefa.objects.get(id=id, usuario=request.user)
    tarefa.delete()
    return redirect('lista_tarefas')
