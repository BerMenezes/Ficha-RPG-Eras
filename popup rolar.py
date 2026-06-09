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

import main

class popup_rolar(Popup):
	def __init__(self, root_widget, **kwargs):
		super(popup_rolar, self).__init__(**kwargs)
		self.root_widget = root_widget
		
		self.title = 'Tela de rolagem de dados'
		self.size_hint [0.8, 0.9]
		
		self.grid_principal = GridLayout(
		cols = 1)
		
		self.add_widget(self.grid_principal)
		
		self.preste_a_rolar = Label(
		text = 'Você está prestes a rolar 1d100. Quer adicionar modificadores?',
		size_hint_y = None,
		height = 150)
		
		self.grid_principal.add_widget(self.prestes_a_rolar)
		
		self.modificadores = TextInput(
		size_hint_y = None,
		height = 75)
		
		self.grid_principal.addd_widget(self.modificadores)
		
		self.resultado = Label(
		text = 'Formula resultante:\n1d100',
		seize_hint_y = None,
		height = 200,
		padding = [0, 25, 0,25])
		
		self.grid_principal.add_widget(self.resultado)
		
		self.grid_principal.add_widget(Label(
		text = "Quer rolar essa formula  quantas vezes?",
		size_hint_y = None,
		height = 150))
		
		self.vezes = TextInput(
		text = '1',
		size_hint = [None, None],
		size = [100, 75])
		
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
		size = [400,  75])
		
		self.stack_botoes.add_widget(self.rolar)