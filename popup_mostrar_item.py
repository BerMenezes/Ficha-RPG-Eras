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

import main

class popup_mostrar_item(Popup):
	def __init__(self, root_widget, **kwargs):
		super(popup_mostrar_item, self).__init__(**kwargs)
		self.root_widget = root_widget
		self.title = 'Motrar item'
		self.size_hint = [0.8, 0.9]
		
		self.grid_principal = GridLayout(
		size_hint = [1, 1],
		cols = 1)
		
		self.add_widget(self.grid_principal)
		
		self.scroll_do_grid = ScrollView(
		do_scroll_y = True,
		do_scroll_x = False)
		
		self.grid_principal.add_widget(self.scroll_do_grid)
		
		self.descrevimento = Label(
		text = 'Clique em um item com informações',
		text_size = [Window.width * 0.7, 1500],
		size_hint_x = 1,
		size_hint_y = None,
		halign = "left",
		valign = "top",
		height = 1500)
		
		self.scroll_do_grid.add_widget(self.descrevimento)
		
		self.stack_botao = StackLayout(
		size_hint_x = 1,
		size_hint_y = None,
		height = 100,
		orientation = 'rl-tb',
		spacing = 25)
		
		self.grid_principal.add_widget(self.stack_botao)
		
		self.fechar = Button(
		text = "Fechar",
		size_hint = [None, None],
		size = [250,  75],
		on_release = self.dismiss)
		
		self.stack_botao.add_widget(self.fechar)
		
		self.rolar_teste = Button(
		text = 'Rolar teste',
		size_hint = [None, None],
		size = [300, 75],
		on_release = self.abrir_rolagem_teste)
		
		self.stack_botao.add_widget(self.rolar_teste)
		
		self.rolar_dano = Button(
		text = 'Rolar Dano',
		size_hint = [None, None],
		size = [300, 75],
		on_release = self.abrir_rolagem_dano)
		
		self.stack_botao.add_widget(self.rolar_dano)
		
		
		###
	def abrir_rolagem_teste(self, instance):
		if self.title in self.root_widget.armas_personagem:
			self.root_widget.abrir_rolar(instance,  f"1d100-{self.root_widget.armas_personagem[self.title]['teste']}")
		if self.title in self.root_widget.magias_personagem:
			self.root_widget.abrir_rolar(instance,  f"1d100-{self.root_widget.magias_personagem[self.title]['teste']}")
			
	def abrir_rolagem_dano(self, instance):
		if self.title in self.root_widget.armas_personagem:
			self.root_widget.abrir_rolar(instance,  f"{self.root_widget.armas_personagem[self.title]['dano']}")
		if self.title in self.root_widget.magias_personagem:
			self.root_widget.abrir_rolar(instance,  f"{self.root_widget.magias_personagem[self.title]['dano']}")