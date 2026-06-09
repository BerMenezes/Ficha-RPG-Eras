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

class popup_alterar_armadura(Popup):
	def __init__(self, root_widget, **kwargs):
		super(popup_alterar_armadura, self).__init__(**kwargs)
		self.root_widget = root_widget
		self.title = "EDITAR ARMADURA"
		self.size_hint = [0.8, 0.9]
	
		self.grid_principal = GridLayout(
		cols = 1)
	
		self.add_widget(self.grid_principal)
	
		self.scroll_principal = ScrollView(
		do_scroll_y = True,
		do_scroll_x = False)
	
		self.grid_principal.add_widget(self.scroll_principal)
	
		self.grid_scrollavel = GridLayout(
		cols = 1,
		size_hint_x = 1,
		size_hint_y = None,
		height = 1400)
	
		self.scroll_principal.add_widget(self.grid_scrollavel)
	
		self.item_que_vai_ser = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		multiline = False)
	
		self.grid_scrollavel.add_widget(self.item_que_vai_ser)
	
		self.descricao = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 300)
	
		self.grid_scrollavel.add_widget(self.descricao)
	
		self.grid_atributos = GridLayout(
		cols = 2)
	
		self.grid_scrollavel.add_widget(self.grid_atributos)
		
		self.grid_atributos.add_widget(Label(
		text = 'Slot:',
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
		
		self.slot = Spinner(
		text = 'Corpo',
		values = [
		'Cabeça',
		'Pescoço',
		'Corpo',
		'Braços',
		'Pés',
		'Dedo',
		'Outro',
		'Escudo'])
		
		self.grid_atributos.add_widget(self.slot)
	
		self.grid_atributos.add_widget(Label(
		text = "Armadura:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.input_armadura = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = '0',
		multiline = False)
	
		self.grid_atributos.add_widget(self.input_armadura)
	
		self.grid_atributos.add_widget(Label(
		text = "Vida:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.vida = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
	
		self.grid_atributos.add_widget(
		self.vida)
	
		self.grid_atributos.add_widget(Label(
		text = "Mana:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
		
		self.mana = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
		
		self.grid_atributos.add_widget(self.mana)
		
		self.grid_atributos.add_widget(Label(
		text = "Força:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.forca = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
	
		self.grid_atributos.add_widget(self.forca)
	
		self.grid_atributos.add_widget(Label(
		text = "Constituicao:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.constituicao = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
	
		self.grid_atributos.add_widget(self.constituicao)
	
		self.grid_atributos.add_widget(Label(
		text = "Destreza:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.destreza = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
	
		self.grid_atributos.add_widget(self.destreza)
	
		self.grid_atributos.add_widget(Label(
		text = "Inteligência:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.inteligencia = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
		
		self.grid_atributos.add_widget(self.inteligencia)
	
		self.grid_atributos.add_widget(Label(
		text = "Sabedoria:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.sabedoria = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
	
		self.grid_atributos.add_widget(self.sabedoria)
	
		self.grid_atributos.add_widget(Label(
		text = "Carisma:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.carisma = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
	
		self.grid_atributos.add_widget(self.carisma)
	
		self.grid_atributos.add_widget(Label(
		text = "Força de Vontade:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.forca_de_vontade = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
	
		self.grid_atributos.add_widget(self.forca_de_vontade)
	
		self.grid_atributos.add_widget(Label(
		text = "Fé:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.fe = TextInput(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
	
		self.grid_atributos.add_widget(self.fe)
	
		self.grid_atributos.add_widget(Label(
		text = "Sorte:",
		size_hint_x = 1,
		size_hint_y = None,
		height = 75))
	
		self.sorte =TextInput(
		size_hint_x =1,
		size_hint_y = None,
		height = 75,
		input_filter = "int",
		text = "0",
		multiline = False)
		
		self.grid_atributos.add_widget(self.sorte)
	
		self.stack_botoes = (StackLayout(
		size_hint_x = 1,
		size_hint_y = None,
		height = 200,
		orientation = "rl-bt",
		spacing = 25,
		padding = [0 , 25, 0, 0]))
	
		self.grid_principal.add_widget(self.stack_botoes)
	
		self.confirmar = Button(
		text =  'Confirmar',
		size_hint = [None, None],
		size = [250, 75],
		on_release = self.funcao_confirmar)
	
		self.stack_botoes.add_widget(self.confirmar)
	
		self.cancelar = Button(
		text = 'Cancelar',
		size_hint = [None, None],
		size = [250, 75],
		on_release = self.acao_cancelar)
	
		self.stack_botoes.add_widget(self.cancelar)
	
		self.remover = Button(
		text = "Remover",
		size_hint = [None, None],
		size = [250, 75],
		on_release = self.funcao_remover)
	
		self.stack_botoes.add_widget(self.remover)
		
		###
		
		self.posicao_botao = None
		self.atualmente_selecionado = None
		self.string_botao_equipamento = None
		self.string_ckbx_equipamento = None
		self.string_editar_equipamento = None
		
		###
		
	def funcao_confirmar(self, instance):
		if eval("self.root_widget." + self.string_botao_equipamento + ".text") in self.root_widget.armaduras_personagem:
			del self.root_widget.armaduras_personagem[eval("self.root_widget." + self.string_botao_equipamento + ".text")]
		
		self.root_widget.grid_armadura.children[self.posicao_botao].text = self.item_que_vai_ser.text
		
		self.root_widget.armaduras_personagem[self.item_que_vai_ser.text] = {
		"nome": self.item_que_vai_ser.text,
		"descricao": self.descricao.text,
		"slot": self.slot.text,
		"armadura": self.input_armadura.text,
		"vida": self.vida.text,
		"mana": self.mana.text,
		"forca": self.forca.text,
		"constituicao": self.constituicao.text,
		"destreza": self.destreza.text,
		"inteligencia": self.inteligencia.text,
		"sabedoria": self.sabedoria.text,
		"carisma": self.carisma.text,
		"forca de vontade": self.forca_de_vontade.text,
		"fe": self.fe.text,
		"sorte": self.sorte.text}
		
		
		if self.root_widget.armaduras_personagem[self.item_que_vai_ser.text]["slot"] == "Dedo":
			if hasattr(self.root_widget.grid_armadura.children[self.posicao_botao - 1], "group"):
				self.root_widget.grid_armadura.children[self.posicao_botao - 1].group = None
				self.root_widget.grid_armadura.children[self.posicao_botao - 1].grupo_customizado = "Dedo"			
		
		elif self.root_widget.armaduras_personagem[self.item_que_vai_ser.text]["slot"] != "Dedo":
			self.root_widget.grid_armadura.children[self.posicao_botao - 1].group = self.root_widget.armaduras_personagem[self.item_que_vai_ser.text]["slot"] 
			if hasattr(self.root_widget.grid_armadura.children[self.posicao_botao - 1], "group"):
				self.root_widget.grid_armadura.children[self.posicao_botao - 1].group = None
		else:
			if hasattr(self.root_widget.grid_armadura.children[self.posicao_botao - 1], "group"):
				self.root_widget.grid_armadura.children[self.posicao_botao - 1].group = None
			if hasattr(self.root_widget.grid_armadura.children[self.posicao_botao - 1], "grupo_customizado"):
				self.root_widget.grid_armadura.children[self.posicao_botao - 1].groupo_customizado = None
			
		
		self.dismiss()
		self.acao_cancelar(self.cancelar)
		
	def funcao_remover(self, instance):
			if eval("self.root_widget." + self.string_botao_equipamento + ".text") in self.root_widget.armaduras_personagem:
					del self.root_widget.armaduras_personagem[eval("self.root_widget." + self.string_botao_equipamento + ".text")]
			self.root_widget.grid_armadura.remove_widget(eval("self.root_widget." + self.string_botao_equipamento))
			delattr(self.root_widget, self.string_botao_equipamento)
			self.root_widget.grid_armadura.remove_widget(eval("self.root_widget." + self.string_ckbx_equipamento))
			delattr(self.root_widget, self.string_ckbx_equipamento)
			self.root_widget.grid_armadura.remove_widget(eval("self.root_widget." + self.string_editar_equipamento))
			delattr(self.root_widget, self.string_editar_equipamento)
					
			self.dismiss()
					
	def acao_cancelar(self, instance):
		self.item_que_vai_ser.text = ''
		self.descricao.text = ''
		self.slot.text = 'Corpo'
		self.input_armadura.text = '0'
		self.vida.text = '0'
		self.mana.text = '0'
		self.forca.text = '0'
		self.constituicao.text = '0'
		self.destreza.text = '0'
		self.inteligencia.text = '0'
		self.sabedoria.text = '0'
		self.carisma.text = '0'
		self.forca_de_vontade.text ='0'
		self.fe.text = '0'
		self.sorte.text = '0'
		self.dismiss()