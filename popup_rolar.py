import kivy
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.checkbox import CheckBox
from kivy.uix.stacklayout import StackLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.image import Image
from kivy.graphics import Color, RoundedRectangle
from kivy.uix.popup import Popup
from kivy.uix.togglebutton import ToggleButton
from kivy.factory import Factory
from kivy.properties import ObjectProperty
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.uix.checkbox import CheckBox
from kivy.uix.anchorlayout import AnchorLayout
import time
import math
import requests
import random
from sympy import sympify

import main

class popup_rolar(Popup):
	def __init__(self, root_widget, **kwargs):
		super(popup_rolar, self).__init__(**kwargs)
		self.root_widget = root_widget
		
		self.title = 'Tela de rolagem de dados'
		self.size_hint = [0.8, 0.9]
		
		self.grid_principal = GridLayout(
		cols = 1)
		
		self.add_widget(self.grid_principal)
		
		self.prestes_a_rolar = Label(
		text = 'Você está prestes a rolar 1d100.\nQuer adicionar modificadores?',
		size_hint_y = None,
		height = 150)
		
		self.grid_principal.add_widget(self.prestes_a_rolar)
		
		self.modificadores = TextInput(
		size_hint_y = None,
		height = 75,
		multiline = False)
		
		self.modificadores.bind(text = self.atualizar_formula_final)
		
		self.grid_principal.add_widget(self.modificadores)
		
		self.resultado = Label(
		text = 'Formula resultante:\n1d100',
		size_hint_y = None,
		height = 200,
		padding = [0, 25, 0, 25])
		
		
		self.grid_principal.add_widget(self.resultado)
		
		self.grid_principal.add_widget(Label(
		text = "Quer rolar essa formula  quantas vezes?",
		size_hint_y = None,
		height = 150))
		
		self.vezes = TextInput(
		text = '1',
		size_hint = [None, None],
		size = [100, 75],
		multiline = False)
		
		self.grid_principal.add_widget(self.vezes)
		
		self.stack_botoes = StackLayout(
		size_hint_y = None,
		height = 125,
		orientation = 'rl-tb',
		spacing = 25)
		
		self.grid_principal.add_widget(self.stack_botoes)
		
		self.cancelar = Button(
		text = 'Cancelar',
		size_hint = [None, None],
		size = [400, 75])
		
		self.stack_botoes.add_widget(self.cancelar)
		
		self.rolar = Button(
		text = 'Rolar',
		size_hint = [None, None],
		size = [400,  75],
		on_release = self.fazer_rolagem)
		
		self.stack_botoes.add_widget(self.rolar)
		
		self.formula = '1d100'
		
		self.string_rolagem = ""
		
		###
		
	def atualizar_formula_final(self, instance, value):
		self.resultado.text = f'Formula resultante:\n{self.formula}{instance.text}'

	def fazer_rolagem(self, instance):
		
		atr = {
		'força': self.root_widget.Valor_forca.text,
		'destreza': self.root_widget.Valor_destreza.text,
		'constituição': self.root_widget.Valor_constituicao.text,
		'inteligencia': self.root_widget.Valor_inteligencia.text,
		'sabdoria': self.root_widget.Valor_sabedoria.text,
		'carisma': self.root_widget.Valor_carisma.text,
		'força de vontade': self.root_widget.Valor_forca_de_vontade.text,
		'fé': self.root_widget.Valor_fe.text,
		'sorte': self.root_widget.Valor_sorte.text,
		'for': self.root_widget.Valor_forca.text,
		'des': self.root_widget.Valor_destreza.text,
		'con': self.root_widget.Valor_constituicao.text,
		'int': self.root_widget.Valor_inteligencia.text,
		'sab': self.root_widget.Valor_sabedoria.text,
		'car': self.root_widget.Valor_carisma.text,
		'fdv': self.root_widget.Valor_forca_de_vontade.text,
		'sor': self.root_widget.Valor_sorte.text,
		}
		
		formula = f'{self.formula}{self.modificadores.text}'
		
		vezes = int(self.vezes.text)
		
		string_final = ''
		
		for vez in range(vezes):
			formula_nova = formula.lower()
			
			formula_nova = formula_nova.replace(' ', '')
			formula_nova = formula_nova.replace('+', '@+@')
			formula_nova = formula_nova.replace('-', '@-@')
			formula_nova = formula_nova.replace('*', '@*@')
			formula_nova = formula_nova.replace('/', '@/@')
			formula_nova = formula_nova.replace('(', '@(@')
			formula_nova = formula_nova.replace(')', '@)@')

			partes = formula_nova.split('@')
			
			for parte in partes:
				if parte in atr.keys():
					partes[partes.index(parte)] = atr[parte] 

			for parte in partes:
				if 'd' in parte:
					elementos_parte = parte.split('d')
				
					soma_dados = 0
					
					conjunto = []

					for dado in range(int(elementos_parte[0])):
						resultado_dado = random.randint(1, int(elementos_parte[1]))
						
						conjunto.append(resultado_dado)
				
					partes[partes.index(parte)] = conjunto
			
			partes_para_total = partes
			
			for parte in partes_para_total:
				if isinstance(parte, list):
					parte_somada = sum(parte)
					partes_para_total[partes_para_total.index(parte)] = parte_somada
			
			for parte in partes:
				partes[partes.index(parte)] = str(parte)
				
			for parte in partes_para_total:
				partes_para_total[partes_para_total.index(parte)] = str(parte)
				
			string_somar = "".join(partes_para_total)
				
			soma = sympify(string_somar)
			
			string_final += f'{"".join(partes)} = {soma}\n'
		
		if str(soma).replace(".", "").isdecimal():
			mensagem =f'{self.root_widget.Dados_pessoais.Botao_nome.text} rolou {formula}\n\n{string_final}'
			self.root_widget.abrir_aviso(mensagem)
			
			webhook_url = "https://discord.com/api/webhooks/1496642360417980519/QOSdpuItyuat8jtDlYjU5KhyYx4BkCO2iSXkWNG-nVYc8XaJiVkyJuoLEH50OqwivZEx"
			
			data = {
			"content": f"`{mensagem}`",
			"username": "Ficha RPG Eras"}
			
			response = requests.post(webhook_url, json=data)
		else:
			self.root_widget.abrir_aviso(f"Algo deu errado ao lar os dados!\nVeja se não digotou nada errado.\n{formula_nova}\n{soma}")
