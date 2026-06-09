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

import main

class popup_alterar(Popup):
	def __init__(self, root_widget, **kwargs):
		super(popup_alterar, self).__init__(**kwargs)
		self.root_widget = root_widget
		
		self.title = 'MODIFICAR'
		self.size_hint = [0.8, 0.9]
		self.grid_principal = GridLayout(
		cols = 1)
		
		self.item_que_vai_ser = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		multiline = False)
		
		self.string_botao = None
		self.string_grid = None
		self.string_editar = None
		
		self.add_widget(self.grid_principal)
		
		self.grid_principal.add_widget(self.item_que_vai_ser)
		
		self.descricao = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 300)
		
		self.grid_principal.add_widget(self.descricao)
		
		self.grid_info = GridLayout(
		cols = 2)
		
		self.grid_principal.add_widget(self.grid_info)
		
		self.grid_info.add_widget(
		Label(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		text = "Teste: d100 - ",
		markup = True,
		text_size = [13*27, 75],
		halign = "right"))
		
		self.atributo_teste = Spinner(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		text = "Forca",
		values = [
		"Forca",
		"Destreza",
		"Constituicao",
		"Inteligência",
		"Sabdoria",
		"Carisma",
		"Força de vontade",
		"Fé",
		"Sorte"])
		
		self.grid_info.add_widget(self.atributo_teste)
		
		self.grid_info.add_widget(
		Label(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		text = "Dano:",
		markup = True,
		text_size = [13*27, 75],
		halign = "right"))
		
		self.dano = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		multiline = False)
		
		self.grid_info.add_widget(self.dano)
		
		
		
		self.grid_info.add_widget(
		Label(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		text = "Dano mínimo:",
		markup = True,
		text_size = [13*27, 75],
		halign = "right"))
		
		self.dano_minimo = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		multiline = False)
		
		self.grid_info.add_widget(self.dano_minimo)
		
		self.label_mana = Label(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		text = "Custo de mana:",
		markup = True,
		text_size = [13*27, 75],
		halign = "right")
		
		self.grid_info.add_widget(self.label_mana)
		
		self.input_mana = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		multiline = False)
		
		self.grid_info.add_widget(self.input_mana)
		
		self.stack_botoes = StackLayout(
		size_hint_x = 1,
		size_hint_y = None,
		height = 100,
		padding = [0, 25, 0, 0],
		spacing = 10,
		orientation = 'rl-tb')
		
		self.confirmar = Button(
		size_hint = [None, None],
		size = [250, 75],
		text = 'Confirmar',
		on_release = self.acao_confirmar)
		
		self.stack_botoes.add_widget(self.confirmar)
		
		self.cancelar = Button(
		size_hint = [None, None],
		size = [250, 75],
		text = 'Cancelar',
		on_release = self.acao_cancelar)
		
		self.stack_botoes.add_widget(self.cancelar)
		
		self.remover = Button(
		size_hint = [None, None],
		size = [250, 75],
		text = 'Remover',
		on_release = self.acao_remover)
		
		self.stack_botoes.add_widget(self.remover)
		
		self.grid_principal.add_widget(self.stack_botoes)
	
	def acao_confirmar(self, instance):
					dicionario = None
					botao = getattr(self.root_widget, self.string_botao)
					if self.string_grid == "grid_magias":
						dicionario = self.root_widget.magias_personagem
						
						if botao.text in dicionario:
							del dicionario[botao.text]
						dicionario[self.item_que_vai_ser.text] = {
						"nome": self.item_que_vai_ser.text,
						"descricao": self.descricao.text,
						"teste": self.atributo_teste.text,
						"dano": self.dano.text,
						"dano minimo": self.dano_minimo.text,
						"mana": self.input_mana.text}	
					elif self.string_grid == "grid_armas":
						dicionario = self.root_widget.armas_personagem
						if botao.text in dicionario:
							del dicionario[botao.text]
						dicionario[self.item_que_vai_ser.text] = {
						"nome": self.item_que_vai_ser.text,
						"descricao": self.descricao.text,
						"teste": self.atributo_teste.text,
						"dano": self.dano.text,
						"dano minimo": self.dano_minimo.text}
					elif self.string_grid == "grid_itens":
						dicionario = self.root_widget.itens_personagem
						if botao.text in dicionario:
							del dicionario[botao.text]
						dicionario[self.item_que_vai_ser.text] = {
							"descricao": self.descricao.text
							}
					botao.text = self.item_que_vai_ser.text
					self.dismiss()
					self.acao_cancelar(self.cancelar)
		
	def acao_remover(self, instance):
		grid = getattr(self.root_widget, self.string_grid, 0)
		grid.remove_widget(getattr(self.root_widget, self.string_editar, 0))
		grid.remove_widget(getattr(self.root_widget, self.string_botao, 0))
		delattr(self.root_widget, self.string_botao)
		delattr(self.root_widget, self.string_editar)
		if hasattr(self.root_widget, self.string_qtd):
			grid.remove_widget(getattr(self.root_widget, self.string_qtd))
			delattr(self.root_widget, self.string_qtd)
		self.dismiss()
		
	def acao_cancelar(self, instance):
		self.atributo_teste.text = "Força"
		self.dano.text = "0"
		self.dano_minimo.text = "0"
		self.input_mana.text = "0"
		self.descricao.text = "0"
		self.dismiss()
		
		