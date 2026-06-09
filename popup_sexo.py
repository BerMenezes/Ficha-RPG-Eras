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

class Popup_input_sexo(Popup):
	def __init__(self, root_widget, **kwargs):
		super(Popup_input_sexo, self).__init__(**kwargs)
		self.root_widget = root_widget
		self.title='Escolha o sexo de seu personagem'
		self.size_hint_x=0.8
		self.size_hint_y=None
		self.height=400
		
		self.Grid_sexo = GridLayout(
		cols=1,
		spacing=25)
		
		self.Grid_sexo.Grid_opcoes = GridLayout(
		cols=2)
		self.Grid_sexo.Grid_opcoes.Botao_homem = ToggleButton(
		text='Homem',
		group='sexo')
		self.Grid_sexo.Grid_opcoes.Botao_mulher = ToggleButton(
		text='Mulher',
		group='sexo')
	
		self.Grid_sexo.Grid_opcoes.add_widget(self.Grid_sexo.Grid_opcoes.Botao_homem)
		self.Grid_sexo.Grid_opcoes.add_widget(self.Grid_sexo.Grid_opcoes.Botao_mulher)
		self.add_widget(self.Grid_sexo)
		self.Grid_sexo.add_widget(self.Grid_sexo.Grid_opcoes)
		
		self.Grid_sexo.Botoes = StackLayout(
		orientation='rl-tb',
		spacing=25,
		padding=[0, 25, 0, 0])
		
		self.Grid_sexo.Botoes.Confirmar = Button(
		text='Confirmar',
		size_hint=[None, None],
		size=[250, 75],
		on_release=self.confirmar_sexo)
		
		self.Grid_sexo.Botoes.Cancelar = Button(
		text='Cancelar',
		size_hint=[None, None],
		size=[250, 75],
		on_release=self.dismiss)
		
		self.Grid_sexo.Botoes.add_widget(self.Grid_sexo.Botoes.Confirmar)
		self.Grid_sexo.Botoes.add_widget(self.Grid_sexo.Botoes.Cancelar)
		self.Grid_sexo.add_widget(self.Grid_sexo.Botoes)
	
	def confirmar_sexo(self, instance):
				btn_homem = self.Grid_sexo.Grid_opcoes.Botao_homem
				btn_mulher = self.Grid_sexo.Grid_opcoes.Botao_mulher
				
				if btn_homem.state == 'down':
					self.root_widget.Dados_pessoais.Botao_sexo.text = btn_homem.text
					self.root_widget.Dados_pessoais.Botao_sexo.size_hint = [None, None]
					self.root_widget.Dados_pessoais.Botao_sexo.size = [len(btn_homem.text)*40, 75]
					self.dismiss()
				elif btn_mulher.state == 'down':
					self.root_widget.Dados_pessoais.Botao_sexo.text = btn_mulher.text
					self.root_widget.Dados_pessoais.Botao_sexo.size_hint = [None, None]
					self.root_widget.Dados_pessoais.Botao_sexo.size = [len(btn_mulher.text)*35, 75]
					self.dismiss()	