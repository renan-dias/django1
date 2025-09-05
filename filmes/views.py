def excluir_filme(request, pk):
	filme = get_object_or_404(Filme, pk=pk)
	if request.method == 'POST':
		filme.delete()
		return redirect('home')
	return render(request, 'filmes/excluir_filme.html', {'filme': filme})
from django.http import JsonResponse
def buscar_tmdb(request):
	termo = request.GET.get('q', '')
	if not termo:
		return JsonResponse({'resultados': []})
	url = f'https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&language=pt-BR&query={termo}'
	try:
		resposta = requests.get(url)
		if resposta.status_code == 200:
			dados = resposta.json()
			return JsonResponse({'resultados': dados.get('results', [])})
		return JsonResponse({'resultados': []})
	except Exception:
		return JsonResponse({'resultados': []})
import requests

TMDB_API_KEY = 'ee2c0dac33fddb8ac2c599b250b08898'
TMDB_URL_POPULARES = 'https://api.themoviedb.org/3/movie/popular?language=pt-BR&api_key=' + TMDB_API_KEY

def buscar_filmes_populares():
	try:
		resposta = requests.get(TMDB_URL_POPULARES)
		if resposta.status_code == 200:
			dados = resposta.json()
			return dados.get('results', [])
		return []
	except Exception:
		return []
from django.shortcuts import render, redirect, get_object_or_404
from .models import Filme
from .forms import FilmeForm

def home(request):
	filmes = list(Filme.objects.order_by('-data_criacao'))
	filmes_populares = buscar_filmes_populares()[:5]
	# Unir filmes cadastrados e populares (sem duplicar pelo título)
	titulos_cadastrados = {f.titulo for f in filmes}
	filmes_carrossel = filmes[:]
	for f in filmes_populares:
		if f['title'] not in titulos_cadastrados:
			filmes_carrossel.append(f)
	return render(request, 'filmes/home.html', {
		'filmes': filmes,
		'filmes_carrossel': filmes_carrossel
	})

def novo_filme(request):
	if request.method == 'POST':
		form = FilmeForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect('home')
	else:
		form = FilmeForm()
	return render(request, 'filmes/novo_filme.html', {'form': form})

def editar_filme(request, pk):
	filme = get_object_or_404(Filme, pk=pk)
	if request.method == 'POST':
		form = FilmeForm(request.POST, instance=filme)
		if form.is_valid():
			form.save()
			return redirect('home')
	else:
		form = FilmeForm(instance=filme)
	return render(request, 'filmes/editar_filme.html', {'form': form, 'filme': filme})

# Create your views here.
