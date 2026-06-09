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
from kivy.uix.anchorlayout import AnchorLayout
import time
from kivy.core.window import Window

import main
import popup_classe

class Popup_caminho(Popup):
	def __init__(self, root_widget, **kwargs):
		super(Popup_caminho, self).__init__(**kwargs)
		self.root_widget = root_widget
		
		self.popup_classe = popup_classe.Popup_classe(root_widget = self.root_widget)
		self.title = 'CAMINHO'
		self.size_hint = [0.8, 0.9]
		self.largura_popup = self.size_hint[0] - 0.1
		self.grid_principal = GridLayout(
		cols=1,
		size_hint_x=1,
		size_hint_y=None,
		height=1000)
		self.grid_exterior = GridLayout(cols=1)
		self.Scroll_principal = ScrollView(
		do_scroll_x=False,
		do_scroll_y=True)
		
		self.Scroll_principal.add_widget(self.grid_principal)
		
		self.grid_exterior.add_widget(self.Scroll_principal)
		
		
		
		self.add_widget(self.grid_exterior)
		self.descricao_caminhos = Label(
		text='Escolha seu caminho. ele definirá suas vida e mana em seu nível inicial e o quanto elas aumentarão em seus níveis seguites',
		text_size=[int(Window.width * self.largura_popup), None],
		size_hint_x=1,
		size_hint_y=None,
		height=300)
		self.grid_principal.add_widget(self.descricao_caminhos)
		
		self.grid_caminhos = GridLayout(
		cols=3,
		spacing=10,
		size_hint_x=1,
		size_hint_y=None,
		height=75+75+20)
		
		self.botao_caminho_forca = ToggleButton(
		text='Caminho da força',
		group='caminhos',
		size_hint=[0.3, 1],
		text_size=[int((Window.width * self.largura_popup) * 0.3), None],
		padding=[0, 10, 0, 10])
		
		self.grid_caminhos.add_widget(self.botao_caminho_forca)
		
		self.botao_caminho_magia = ToggleButton(
		text='Caminho da magia',
		group='caminhos',
		size_hint=[0.3, 1],
		text_size=[int((Window.width * self.largura_popup) * 0.3), None],
		padding=[0, 10, 0, 10])
		
		self.grid_caminhos.add_widget(self.botao_caminho_magia)
		
		self.botao_caminho_misto = ToggleButton(
		text='Caminho misto',
		group='caminhos',
		size_hint=[0.3, 1],
		text_size=[int((Window.width * self.largura_popup) * 0.3), None],
		padding=[0, 10, 0, 10])
		
		self.grid_caminhos.add_widget(self.botao_caminho_misto)
		
		self.grid_principal.add_widget(self.grid_caminhos)
		
		self.texto_caminho_forca = 'O caminho da força lhe provê:\nVida inicial = constituição + 72\nVida por nível seguinte = 5\n\nMana inicial = sabedoria + 22\nMana por nível seguinte = 2'
		
		self.texto_caminho_magia = 'O caminho da magia lhe provê:\nVida inicial = constituição + 22\nVida por nível seguinte = 2\n\nMana inicial = sabedoria + 72\nMana por nível seguinte = 5'
		
		self.texto_caminho_misto = 'O caminho misto lhe provê:\nVida inicial = constituição + 22\nVida por nível seguinte = 5\n\nMana inicial = sabedoria + 22\nMana por nível seguinte = 5'
		
		self.caminho_escolhido = Label(
		text='Escolha seu caminho',
		text_size=self.descricao_caminhos.text_size,
		size_hint_x=1,
		size_hint_y=None,
		height=(6*75))

		self.grid_principal.add_widget(self.caminho_escolhido)
		
		self.confirmar_cancelar = StackLayout(
		size_hint_x=1,
		size_hint_y=None,
		height=100,
		padding=[0, 25, 0, 0],
		spacing=25,
		orientation='rl-tb')
		
		self.confirmar = Button(
		text='Confirmar',
		size_hint=[None, None],
		size=[250, 75],
		on_release= self.Aplicar_caminho)
		
		self.cancelar = Button(
		text='Canclar',
		size_hint=[None, None],
		size=[250, 75],
		on_release= self.cancelar_caminho
		)
		
		self.confirmar_cancelar.add_widget(self.confirmar)
		self.confirmar_cancelar.add_widget(self.cancelar)
		
		self.grid_exterior.add_widget(self.confirmar_cancelar)
		
		self.botao_caminho_forca.bind(state=self.atualizar_texto_caminho)
		self.botao_caminho_magia.bind(state=self.atualizar_texto_caminho)
		self.botao_caminho_misto.bind(state=self.atualizar_texto_caminho)
		
		
		Window.bind(size=self.Atualizar_tamanhos)
		
		self.estado_toggles = [
		'normal', 'normal', 'normal']
		
		
	def mudar_text_size(self):
		self.descricao_caminhos.text_size[0] = int(Window.width * self.largura_popup)
		self.botao_caminho_forca.text_size[0] = int((Window.width * self.largura_popup) * 0.3)
		self.botao_caminho_magia.text_size[0] = int((Window.width * self.largura_popup) * 0.3)
		self.botao_caminho_misto.text_size[0] = int((Window.width * self.largura_popup) * 0.3)
		self.caminho_escolhido.text_size = self.descricao_caminhos.text_size
		
	def atualizar_texto_caminho(self, instance, value):
		Toggles_caminhos = [
		self.botao_caminho_forca,
		self.botao_caminho_magia,
		self.botao_caminho_misto
		]
		
		Textos_caminhos = [
		self.texto_caminho_forca,
		self.texto_caminho_magia,
		self.texto_caminho_misto,
		'Escolha seu caminho'
		]
		
		for Toggle in Toggles_caminhos:
			if Toggle.state == 'down':
				self.caminho_escolhido.text = Textos_caminhos[Toggles_caminhos.index(Toggle)]
				return 0
		self.caminho_escolhido.text = Textos_caminhos[3]
		return 0

	def atualizar_alturas_widgets(self):
		if Window.width > Window.height:
			self.descricao_caminhos.height = 150
			self.botao_caminho_forca.height = 100
			self.botao_caminho_magia.height = 100
			self.botao_caminho_misto.height = 100
		else:
			self.descricao_caminhos.height = 300
			self.botao_caminho_forca.height = 75 + 75 + 20
			self.botao_caminho_magia.height = 75 + 75 + 20
			self.botao_caminho_misto.height = 75 + 75 + 20
			
	def Atualizar_tamanhos(self, instance, value):
		self.mudar_text_size()
		self.atualizar_alturas_widgets()
		
	def Aplicar_caminho(self, instance):
		Toggles_caminhos = [
		self.botao_caminho_forca,
		self.botao_caminho_magia,
		self.botao_caminho_misto
		]
		
		for Toggle in Toggles_caminhos:
			if Toggle.state == 'down':
				index = Toggles_caminhos.index(Toggle)
				
				self.estado_toggles[index] = 'down'
				
				self.root_widget.vida_inicial = main.Caminhos[index]["vida inicial"] + int(self.root_widget.constituicao_inicial)
				self.root_widget.Vida_maxima.text = str(self.root_widget.vida_inicial)
				
				self.root_widget.mana_inicial = main.Caminhos[index]["mana inicial"] + int(self.root_widget.sabedoria_inicial)
				self.root_widget.Mana_maxima.text = str(self.root_widget.mana_inicial)
				
				self.root_widget.vida_por_nivel = main.Caminhos[index]["vida por nível"]
				self.root_widget.mana_por_nivel = main.Caminhos[index]["mana por nível"]
				
				self.root_widget.caminho = main.Caminhos[index]["nome"]
				
				self.root_widget.Botao_caminho.text = self.root_widget.caminho
				
			else:
				index = Toggles_caminhos.index(Toggle)
				self.estado_toggles[index] = 'normal'
		
		if not self.caminho_escolhido.text == 'Escolha seu caminho':
			self.root_widget.atualizar_vida_e_mana(self.root_widget.nivel, 0)
			self.dismiss()
	
	def cancelar_caminho(self, instance):
		Toggles_caminhos = [
		self.botao_caminho_forca,
		self.botao_caminho_magia,
		self.botao_caminho_misto
		]
		
		for Toggle in Toggles_caminhos:
			index = Toggles_caminhos.index(Toggle)
			Toggle.state = self.estado_toggles[index]
		self.dismiss()
		