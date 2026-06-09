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
import time

import main

class Popup_raca(Popup):
	def __init__(self, root_widget, **kwargs):
		super(Popup_raca, self).__init__(**kwargs)
		self.root_widget = root_widget
		
		self.title = 'RAÇA'
		self.size_hint = [0.8, 0.9]
		
		self.Grid_raca = GridLayout(cols=1)
		self.Grid_raca.Scroll_raca = ScrollView(
		do_scroll_y=True,
		do_scroll_x=False)
		self.Grid_raca.Scroll_raca.Grid_principal = GridLayout(
		cols=1,
		size_hint_y=None,
		height=1000)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Seletor_raca = Spinner(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		text='raça do personagem',
		values=[
		  'Basitin do Leste',
		  'Basitin do Oeste',
		  'Basitin do Norte',
		  'Keidran Lobo',
		  'Keidran Lobo da Neve',
		  'Keidran Raposa',
		  'Keidran Cão',
		  'Keidran Tigre',
		  'Keidran Tigre da Neve',
		  'Keidran Leopardo da Neve',
		  'Keidran Lince',
		  'Keidran Leão',
		  'Humano',
		  'Elfo',
		  'Elfo do Gelo',
		  'Gigante',
		  'Súcubo',
		  'Imp',
		  'Doppleganger',
		  'Lagarto',
		  'Kobold',
		  'Sarjhen',
		  'Equiano',
		  'Orcino',
		  'Drule',
		  'Joffyn',
		  'Skrat',
		  'Hiena'
		])
		self.Grid_raca.Scroll_raca.Grid_principal.Seletor_raca.values.sort()
		
		seletor = self.Grid_raca.Scroll_raca.Grid_principal.Seletor_raca
		
		seletor.bind(text=self.puxar_raca)
		
		
		self.Grid_raca.Scroll_raca.Grid_principal.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Seletor_raca)
		self.add_widget(self.Grid_raca)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos = GridLayout(
		cols=3,
		spacing=15,
		size_hint=[None, None],
		size=[(16*28) + (2*40) + (2*40) + (15*2), (9*75) + (8*15)]
		)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(Label(
		text='Força',
		size_hint=[None, None],
		size=[5*28, 75]))
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=[
		'---',
		'+4',
		'+2',
		'-2',
		'-4']
		)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca)
		
		
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(Label(
		text='Constituição',
		size_hint=[None, None],
		size=[12*28, 75]))
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_constituicao = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_constituicao)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_constituicao = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=[
		'---',
		'+4',
		'+2',
		'-2',
		'-4']
		)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_constituicao)
		
	
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(Label(
		text='Destreza',
		size_hint=[None, None],
		size=[9*28, 75]))
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_destreza = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_destreza)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_destreza = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=[
		'---',
		'+4',
		'+2',
		'-2',
		'-4']
		)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_destreza)
		
		
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(Label(
		text='Inteligência',
		size_hint=[None, None],
		size=[12*28, 75]))

		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_inteligencia = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_inteligencia)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_inteligencia = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=[
		'---',
		'+4',
		'+2',
		'-2',
		'-4']
		)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_inteligencia)
		
		
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(Label(
		text='Sabedoria',
		size_hint=[None, None],
		size=[9*28, 75]))
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sabedoria = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sabedoria)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sabedoria = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=[
		'---',
		'+4',
		'+2',
		'-2',
		'-4']
		)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sabedoria)
		
		
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(Label(
		text='Carisma',
		size_hint=[None, None],
		size=[7*28, 75]))
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_carisma = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_carisma)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_carisma = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=[
		'---',
		'+4',
		'+2',
		'-2',
		'-4']
		)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_carisma)
		
		
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(Label(
		text='Força de Vontade',
		size_hint=[None, None],
		size=[16*28, 75]))
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca_de_vontade = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca_de_vontade)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca_de_vontade = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=[
		'---',
		'+4',
		'+2',
		'-2',
		'-4']
		)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca_de_vontade)
		
		
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(Label(
		text='Fé',
		size_hint=[None, None],
		size=[2*28, 75]))
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_fe = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_fe)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_fe = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=[
		'---',
		'+4',
		'+2',
		'-2',
		'-4']
		)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_fe)
		
	
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(Label(
		text='Sorte',
		size_hint=[None, None],
		size=[5*28, 75]))
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sorte = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sorte)
		
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sorte = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=[
		'---',
		'+4',
		'+2',
		'-2',
		'-4']
		)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sorte)
		
		
		
		self.Grid_raca.Scroll_raca.Grid_principal.add_widget(self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos)
		self.Grid_raca.Botoes = StackLayout(
		orientation='rl-tb',
		padding=[0, 25, 0,  0],
		spacing=[25],
		size_hint_y=None,
		height=125)
		
		self.Grid_raca.Botoes.Confirmar = Button(
		text='Confirmar',
		size_hint=[None, None],
		size=[250, 75],
		on_release=self.passar_para_a_final
		)
		
		self.Grid_raca.Botoes.Cancelar = Button(
		text='Cancelar',
		size_hint=[None, None],
		size=[250, 75],
		on_release=self.dismiss
		)
		
		self.Grid_raca.Botoes.add_widget(self.Grid_raca.Botoes.Confirmar)
		self.Grid_raca.Botoes.add_widget(self.Grid_raca.Botoes.Cancelar)
		self.Grid_raca.add_widget(self.Grid_raca.Scroll_raca)
		self.Grid_raca.Scroll_raca.add_widget(self.Grid_raca.Scroll_raca.Grid_principal)
		self.Grid_raca.add_widget(self.Grid_raca.Botoes)
		
		Seletor_forca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca
		Seletor_constituicao = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_constituicao
		Seletor_destreza = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_destreza
		Seletor_inteligencia = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_inteligencia
		Seletor_sabedoria = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sabedoria
		Seletor_carisma = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_carisma
		Seletor_forca_de_vontade = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca_de_vontade
		Seletor_fe = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_fe
		Seletor_sorte = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sorte
	
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca.bind(text=self.refazer_lista_de_opcoes)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_constituicao.bind(text=self.refazer_lista_de_opcoes)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_destreza.bind(text=self.refazer_lista_de_opcoes)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_inteligencia.bind(text=self.refazer_lista_de_opcoes)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sabedoria.bind(text=self.refazer_lista_de_opcoes)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sabedoria.bind(text=self.refazer_lista_de_opcoes)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_carisma.bind(text=self.refazer_lista_de_opcoes)
		Seletor_forca_de_vontade.bind(text=self.refazer_lista_de_opcoes)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca_de_vontade.bind(text=self.refazer_lista_de_opcoes)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_fe.bind(text=self.refazer_lista_de_opcoes)
		self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sorte.bind(text=self.refazer_lista_de_opcoes)
			
		self.lista_opcoes = ['---', '+4', '+2', '-2', '-4']
		
		
	def puxar_raca(self, instance, text):
		valor_forca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca
		valor_constituicao = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_constituicao
		valor_destreza = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_destreza
		valor_inteligencia = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_inteligencia
		valor_sabedoria = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sabedoria
		valor_carisma = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_carisma
		valor_forca_de_vontade = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca_de_vontade
		valor_fe = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_fe
		valor_sorte = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sorte
		
		select_forca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca
		select_constituicao = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_constituicao
		select_destreza = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_destreza
		select_inteligencia = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_inteligencia
		select_sabedoria = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sabedoria
		select_carisma = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_carisma 
		select_forca_de_vontade = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca_de_vontade
		select_fe = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_fe
		select_sorte = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sorte
			
		if main.Racas[text]:
			valor_forca.text = str(main.Racas[text]['Forca'])
			valor_constituicao.text = str(main.Racas[text]['Constituicao'])
			valor_destreza.text = str(main.Racas[text]['Destreza'])
			valor_inteligencia.text = str(main.Racas[text]['Inteligencia'])
			valor_sabedoria.text = str(main.Racas[text]['Sabedoria'])
			valor_carisma.text = str(main.Racas[text]['Carisma'])
			valor_forca_de_vontade.text = str(main.Racas[text]['ForcaDeVontade'])
			valor_fe.text = str(main.Racas[text]['Fe'])
			valor_sorte.text = str(main.Racas[text]['Sorte'])
		
		if main.Racas[text]['Coringa']:
			select_forca.opacity = 1
			select_forca.disabled = False
			
			select_constituicao.opacity = 1
			select_constituicao.disabled = False
			
			select_destreza.opacity = 1
			select_destreza.disabled = False
			
			select_inteligencia.opacity = 1
			select_inteligencia.disabled = False
			
			select_sabedoria.opacity = 1
			select_sabedoria.disabled = False
			
			select_carisma.opacity = 1
			select_carisma.disabled = False
			
			select_forca_de_vontade.opacity = 1
			select_forca_de_vontade.disabled = False
			
			select_fe.opacity = 1
			select_fe.disabled = False
			
			select_carisma.opacity = 1
			select_carisma.disabled = False
			
			select_sorte.opacity = 1
			select_sorte.disabled = False
		else:
			select_forca.opacity = 0
			select_forca.disabled = True
			
			select_constituicao.opacity = 0
			select_constituicao.disabled = True
			
			select_destreza.opacity = 0
			select_destreza.disabled = True
			
			select_inteligencia.opacity = 0
			select_inteligencia.disabled = True
			
			select_sabedoria.opacity = 0
			select_sabedoria.disabled = True
			
			select_carisma.opacity = 0
			select_carisma.disabled = True
			
			select_forca_de_vontade.opacity = 0
			select_forca_de_vontade.disabled = True
			
			select_fe.opacity = 0
			select_fe.disabled = True
			
			select_carisma.opacity = 0
			select_carisma.disabled = True
			
			select_sorte.opacity = 0
			select_sorte.disabled = True
			
			
	def refazer_lista_de_opcoes(self, instace, text):
		select_forca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca
		select_constituicao = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_constituicao
		select_destreza = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_destreza
		select_inteligencia = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_inteligencia
		select_sabedoria = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sabedoria
		select_carisma = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_carisma 
		select_forca_de_vontade = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_forca_de_vontade
		select_fe = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_fe
		select_sorte = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Select_sorte

		valor_forca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca
		valor_constituicao = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_constituicao
		valor_destreza = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_destreza
		valor_inteligencia = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_inteligencia
		valor_sabedoria = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sabedoria
		valor_carisma = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_carisma
		valor_forca_de_vontade = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca_de_vontade
		valor_fe = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_fe
		valor_sorte = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sorte
		
		valores = [
		valor_forca,
		valor_constituicao,
		valor_destreza,
		valor_inteligencia,
		valor_sabedoria,
		valor_carisma,
		valor_forca_de_vontade,
		valor_fe,
		valor_sorte
		]				
		
		selects = [
		select_forca,
		select_constituicao,
		select_destreza,
		select_inteligencia,
		select_sabedoria,
		select_carisma,
		select_forca_de_vontade,
		select_fe,
		select_sorte
		]
		
		lista_selecionados = []
		
		for i in selects:
			if i.text != '---':
				lista_selecionados.append(i.text)
		
		conjunto_opcoes = set(self.lista_opcoes)
		conjunto_selecionados = set(lista_selecionados)
		
		diferenca = conjunto_opcoes.difference(conjunto_selecionados)
		
		
		nova_lista = list(diferenca)
		nova_lista.sort()
		
		for select in selects:
			select.values = nova_lista
		
		time.sleep(0.25)
		
		for select in selects:
				index = selects.index(select)
				
				if valores[index].text == '---' or select.text == '---':
					valores[index].text = '0'
				else:
					valores[index].text = select.text
					
	def passar_para_a_final(self, instance):
			texto_raca = self.Grid_raca.Scroll_raca.Grid_principal.Seletor_raca.text
			
			if texto_raca in main.Racas:
				self.root_widget.Dados_pessoais.Botao_raca.text = texto_raca
				self.root_widget.Dados_pessoais.Botao_raca.size = [30 * len(texto_raca), 75]
				
				self.root_widget.forca_raca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca.text
				self.root_widget.destreza_raca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_destreza.text
				self.root_widget.constituicao_raca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_constituicao.text
				self.root_widget.inteligencia_raca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_inteligencia.text
				self.root_widget.sabedoria_raca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sabedoria.text
				self.root_widget.carisma_raca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_carisma.text
				self.root_widget.forca_de_vontade_raca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca_de_vontade.text
				self.root_widget.fe_raca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_fe.text
				self.root_widget.sorte_raca = self.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sorte.text
				self.root_widget.raca_raca = self.Grid_raca.Scroll_raca.Grid_principal.Seletor_raca.text
				
				self.dismiss()