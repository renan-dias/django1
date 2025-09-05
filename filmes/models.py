
from django.db import models

class Filme(models.Model):
	titulo = models.CharField('Título', max_length=200)
	descricao = models.TextField('Descrição')
	url_poster = models.URLField('URL do Pôster', blank=True)
	sala = models.CharField('Sala', max_length=50, blank=True)
	horario = models.TimeField('Horário', blank=True, null=True)
	data_criacao = models.DateTimeField('Data de Criação', auto_now_add=True)

	def __str__(self):
		return self.titulo

# Create your models here.
