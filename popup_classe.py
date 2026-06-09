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

import popup_raca
import main



class Popup_classe(Popup):
	def __init__(self, root_widget, **kwargs):
		super(Popup_classe, self).__init__(**kwargs)
		self.root_widget = root_widget
		
		self.title = 'CLASSE'
		self.size_hint = [0.8, 0.9]
		
		self.Grid_principal = GridLayout(
		cols=1)
		
		self.Grid_principal.Scroll_classe = ScrollView()
		
		self.Grid_principal.Scroll_classe.Grid_classe = GridLayout(
		spacing=25,
		cols=1,
		size_hint=[None, None],
		size=[1500, 2500])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Seletor_classe = Spinner(
		size_hint_x=1,
		size_hint_y=None,
		height=75,
		text='Classe do personagem',
		values=[
		'Guerreiro',
		'Mago',
		'Ladrão',
		'Cavaleiro',
		'Clérigo',
		'Arqueiro',
		'Acrobata',
		'Criada',
		'Mercenário',
		'Assassino Aracano']
		)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Seletor_classe.bind(text=self.puxar_classe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Seletor_classe.values.sort()
		
		self.Grid_principal.Scroll_classe.Grid_classe.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Seletor_classe)
		
		self.Grid_principal.Scroll_classe.add_widget(self.Grid_principal.Scroll_classe.Grid_classe)
		
		self.Grid_principal.add_widget(self.Grid_principal.Scroll_classe)
		
		self.add_widget(self.Grid_principal)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos = GridLayout(
		cols=8)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Atributo',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Racial',
		size_hint=[None, None],
		size=[30*6, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Classe',
		size_hint=[None, None],
		size=[30*6, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Dados',
		size_hint=[None, None],
		size=[30*5, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Total',
		size_hint=[None, None],
		 size=[30*5, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Força',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_racial = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_racial.bind(text=self.somar_forca)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_racial)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_classe = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_classe.bind(text=self.somar_forca)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_classe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_dados = TextInput(
		multiline=False,
		size_hint=[None, None],
		size=[30*5, 75],
		input_filter='int',
		)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_dados.bind(text=self.somar_forca)
		
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_dados)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_total = Label(
		text='0',
		size_hint=[None, None],
		size=[30*5, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_total)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Constituição',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_racial = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_racial.bind(text=self.somar_constituicao)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_racial)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_classe = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75]
		)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_classe.bind(text=self.somar_constituicao)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_classe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_dados = TextInput(
		size_hint=[None, None],
		size=[30*5, 75],
		multiline=False,
		input_filter='int',
		)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_dados.bind(text=self.somar_constituicao)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_dados)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_total = Label(
		text='0',
		size_hint=[None, None],
		size=[30*5, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_total)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Destreza',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_racial = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_racial.bind(text=self.somar_destreza)
		
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_racial)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_classe = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_classe.bind(text=self.somar_destreza)
		
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_classe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_dados = TextInput(
		size_hint=[None, None],
		size=[30*5, 75],
		multiline=False,
		input_filter='int',
		)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_dados.bind(text=self.somar_destreza)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_dados)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_total = Label(
		text='0',
		size_hint=[None, None],
		size=[30*5, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_total)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Inteligência',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_racial = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_racial)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_racial.bind(text=self.somar_inteligencia)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_classe = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_classe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_classe.bind(text=self.somar_inteligencia)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2,  75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_dados = TextInput(
		size_hint=[None, None],
		size=[30*5, 75],
		input_filter='int',
		multiline = False)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_dados)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_dados.bind(text=self.somar_inteligencia)
		
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_total = Label(
		text='0',
		size_hint=[None, None],
		size=[30*5, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_total)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Sabedoria',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_racial = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_racial)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_racial.bind(text=self.somar_sabedoria)
		
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_classe = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_classe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_classe.bind(text=self.somar_sabedoria)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2,  75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_dados = TextInput(
		size_hint=[None, None],
		size=[30*5, 75],
		input_filter='int',
		multiline = False)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_dados)
		
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_dados.bind(text=self.somar_sabedoria)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_total = Label(
		text='0',
		size_hint=[None, None],
		size=[30*5, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_total)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Carisma',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_racial = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_racial.bind(text=self.somar_carisma)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_racial)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_classe = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_classe)
		
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_classe.bind(text=self.somar_carisma)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2,  75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_dados = TextInput(
		size_hint=[None, None],
		size=[30*5, 75],
		input_filter='int',
		multiline = False)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_dados)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_dados.bind(text=self.somar_carisma)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_total = Label(
		text='0',
		size_hint=[None, None],
		size=[30*5, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_total)
		
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Força de vontade',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_racial = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_racial)

		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_racial.bind(text=self.somar_Forca_de_vontade)
						
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_classe = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_classe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_classe.bind(text=self.somar_Forca_de_vontade)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2,  75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_dados = TextInput(
		size_hint=[None, None],
		size=[30*5, 75],
		input_filter='int',
		multiline = False)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_dados)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_dados.bind(text=self.somar_Forca_de_vontade)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_total = Label(
		text='0',
		size_hint=[None, None],
		size=[30*5, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_total)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Fé',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_racial = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_racial)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_racial.bind(text=self.somar_Fe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_classe = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_classe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_classe.bind(text=self.somar_Fe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2,  75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_dados = TextInput(
		size_hint=[None, None],
		size=[30*5, 75],
		input_filter='int',
		multiline = False)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_dados)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_dados.bind(text=self.somar_Fe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_total = Label(
		text='0',
		size_hint=[None, None],
		size=[30*5, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_total)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='Sorte',
		size_hint=[None, None],
		size=[30*12, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_racial = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_racial)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_racial.bind(text=self.somar_Sorte)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_classe = Label(
		text='0',
		size_hint=[None, None],
		size=[30*6, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_classe)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_classe.bind(text=self.somar_Sorte)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='+',
		size_hint=[None, None],
		size=[30*2,  75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_dados = TextInput(
		size_hint=[None, None],
		size=[30*5, 75],
		input_filter='int',
		multiline = False)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_dados)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_dados.bind(text=self.somar_Sorte)
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(Label(
		text='=',
		size_hint=[None, None],
		size=[30*2, 75]))
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_total = Label(
		text='0',
		size_hint=[None, None],
		size=[30*5, 75])
		
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_total)
		
		self.Grid_principal.Scroll_classe.Grid_classe.add_widget(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos)
		
		
		self.magias_e_equipamentos = Label(
		text = f"[b]Armas:[/b]\n    \u2022 ---\n        ---\n\n    \u2022 ---\n        ---\n\n    \u2022 ---\n        ---\n\n[b]Magias:[/b]\n   \u2022 ---\n       --\n\n   \u2022 ---\n       ---\n\n[b]Armadura:[/b]\n   ---\n        ---\n\n[b]Equipamento:[/b]\n   ---\n\n[b]Itens[/b]\n    ---",
		markup = True,
		text_size = [Window.width * 0.7, 1500],
		halign = "left",
		valign = "top",
		size_hint = [None, None],
		size = [Window.width * 0.7, 1500])
		
		self.Grid_principal.Scroll_classe.Grid_classe.add_widget(self.magias_e_equipamentos)
		
		Window.bind(width=self.mudar_text_size_magia_e_equipamentos)
		
		self.Grid_principal.Stack_botoes = StackLayout(
		padding=[0, 25, 0, 0],
		spacing=25,
		orientation='rl-tb',
		size_hint_x=1,
		size_hint_y=None,
		height=125)
		
		self.Grid_principal.Stack_botoes.Confirmar = Button(
		text='Confirmar',
		size_hint=[None, None],
		size=[250, 75],
		on_release=self.Passar_para_tabela_final)
		
		self.Grid_principal.Stack_botoes.add_widget(self.Grid_principal.Stack_botoes.Confirmar)
		
		self.Grid_principal.Stack_botoes.Cancelar = Button(
		text='Cancelar',
		size_hint=[None, None],
		size=[250, 75],
		on_release=self.fechar_popup_classe)
		
		self.Grid_principal.Stack_botoes.add_widget(self.Grid_principal.Stack_botoes.Cancelar)
		
		self.Grid_principal.add_widget(self.Grid_principal.Stack_botoes)
		
	def puxar_classe(self, instance, text):
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_classe.text = str(main.Classes[text]['Forca'])
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_classe.text = str(main.Classes[text]['Destreza'])
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_classe.text = str(main.Classes[text]['Constituicao'])
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_classe.text = str(main.Classes[text]['Inteligencia'])
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_classe.text = str(main.Classes[text]['Sabedoria'])
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_classe.text = str(main.Classes[text]['Carisma'])
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_classe.text = str(main.Classes[text]['ForcaDeVontade'])
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_classe.text = str(main.Classes[text]['Fe'])
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_classe.text = str(main.Classes[text]['Sorte'])
		
		arma_1 = main.Classes[text].get("Arma_1", "---")
		arma_2 = main.Classes[text].get("Arma_2", "---")
		arma_3 = main.Classes[text].get("Arma_3", "---")
		
		descricao_arma_1 = main.Armas.get(arma_1, main.Armas["---"])["descricao"]
		descricao_arma_2 = main.Armas.get(arma_2, main.Armas["---"])["descricao"]
		descricao_arma_3 = main.Armas.get(arma_3, main.Armas["---"])["descricao"]
		
		magia_1 = main.Classes[text].get("Magia_1", "---")
		descricao_magia_1 = main.Magias.get(magia_1, main.Magias["---"]).get("descricao", "---")
		
		magia_2 = main.Classes[text].get("Magia_2", "---")
		descricao_magia_2 = main.Magias.get(magia_2, main.Magias["---"]).get("descricao", "---")
		
		armadura = main.Classes[text].get("Armadura", "---")
		descricao_armadura = main.Armaduras.get(armadura, main.Armaduras["---"])["descricao"]
		
		equipamento = main.Classes[text].get("Equipamento", "---")
		
		qtd_item = main.Classes[text]["Item"]['quantidade']
		
		nome_item = main.Classes[text]["Item"]['nome']
		
		self.magias_e_equipamentos.text = f"[b]Armas:[/b]\n    \u2022 {arma_1}\n        {descricao_arma_1}\n\n    \u2022 {arma_2}\n        {descricao_arma_2}\n\n    \u2022 {arma_3}\n        {descricao_arma_3}\n\n[b]Magias:[/b]\n    \u2022 {magia_1}\n        {descricao_magia_1}\n\n   \u2022 {magia_2}\n        {descricao_magia_2}\n\n[b]Armadura:[/b]\n   {armadura}\n        {descricao_armadura}\n\n[b]Equipamento:[/b]\n   {equipamento}\n[b]Itens[/b]\n    {qtd_item} {nome_item}"
		
		
	def somar_forca(self, instance,  text):
		try:
			if self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_dados == '':
				input_forca = 0
			else:
				input_forca = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_dados.text)	
		except ValueError:
			input_forca = 0
		
		try:
			total_forca = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_classe.text) + input_forca
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_total.text = str(total_forca)
		except UnboundLocalError:
			total_forca = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_classe.text)
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_total.text = str(total_forca)
		
		
		
		
	def somar_constituicao(self, instance,  text):
		try:
			if self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_dados == '':
				input_constituica = 0
			else:
				input_constituicao = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_dados.text)	
		except ValueError:
			input_constituicao = 0
		
		try:
			total_constituicao = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_classe.text) + input_constituicao
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_total.text = str(total_constituicao)
		
		except UnboundLocalError:
			total_constituicao = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_classe.text)
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_total.text = str(total_constituicao)
	
	def somar_destreza(self, instance,  text):
		try:
			if self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_dados == '':
				input_destreza = 0
			else:
				input_destreza = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_dados.text)	
		except ValueError:
			input_destreza = 0
		
		try:
			total_destreza = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_classe.text) + input_destreza
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_total.text = str(total_destreza)
		
		except UnboundLocalError:
			total_destreza = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_classe.text)
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_total.text = str(total_destreza)
			
	def somar_inteligencia(self, instance,  text):
		try:
			if self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_dados == '':
				input_inteligecia = 0
			else:
				input_inteligencia = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_dados.text)	
		except ValueError:
			input_inteligencia = 0
		
		try:
			total_inteligencia = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_classe.text) + input_inteligencia
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_total.text = str(total_inteligencia)
		
		except UnboundLocalError:
			total_inteligencia = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_classe.text)
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_total.text = str(total_inteligencia)			

	def somar_sabedoria(self, instance,  text):
		try:
			if self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_dados == '':
				input_sabedoria = 0
			else:
				input_sabedoria = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_dados.text)	
		except ValueError:
			input_sabedoria = 0
		
		try:
			total_sabedoria = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_classe.text) + input_sabedoria
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_total.text = str(total_sabedoria)
		
		except UnboundLocalError:
			total_sabedoria = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_classe.text)
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_total.text = str(total_sabedoria)
			
	def somar_carisma(self, instance,  text):
		try:
			if self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_dados == '':
				input_carisma = 0
			else:
				input_carisma = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_dados.text)	
		except ValueError:
			input_carisma = 0
		
		try:
			total_carisma = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_classe.text) + input_carisma
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_total.text = str(total_carisma)
		
		except UnboundLocalError:
			total_carisma = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_classe.text)
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_total.text = str(total_carisma)
			
	def somar_Forca_de_vontade(self, instance,  text):
		try:
			if self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_dados == '':
				input_forca_de_vontade = 0
			else:
				input_forca_de_vontade = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_dados.text)	
		except ValueError:
			input_forca_de_vontade = 0
		
		try:
			total_forca_de_vontade = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_classe.text) + input_forca_de_vontade
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_total.text = str(total_forca_de_vontade)
		
		except UnboundLocalError:
			total_forca_de_vontade = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_classe.text)
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_total.text = str(total_forca_de_vontade)
			
			
	def somar_Fe(self, instance,  text):
		try:
			if self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_dados == '':
				input_fe = 0
			else:
				input_fe = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_dados.text)	
		except ValueError:
			input_fe = 0
		
		try:
			total_fe = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_classe.text) + input_fe
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_total.text = str(total_fe)
		
		except UnboundLocalError:
			total_fe = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_classe.text)
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_total.text = str(total_fe)
			
	def somar_Sorte(self, instance,  text):
		try:
			if self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_dados == '':
				input_sorte = 0
			else:
				input_sorte = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_dados.text)	
		except ValueError:
			input_sorte = 0
		
		try:
			total_sorte = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_classe.text) + input_sorte
		
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_total.text = str(total_sorte)
		
		except UnboundLocalError:
			total_sorte = int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_racial.text) + int(self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_classe.text)
			self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_total.text = str(total_sorte)

			
	def fechar_popup_classe(self,  instance):
		self.dismiss()
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_dados.text = self.root_widget.dados_forca
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_dados.text =	self.root_widget.dados_constituicao
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_dados.text = self.root_widget.dados_destreza
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_dados.text = self.root_widget.dados_inteligencia
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_dados.text = self.root_widget.dados_sabedoria
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_dados.text = self.root_widget.dados_carisma
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_dados.text = self.root_widget.dados_forca_de_vontade
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_dados.text = self.root_widget.dados_fe
		self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_dados.text = self.root_widget.dados_sorte
		self.Grid_principal.Scroll_classe.Grid_classe.Seletor_classe.text = self.root_widget.classe
		
	def Passar_para_tabela_final(self, instance):
		if self.Grid_principal.Scroll_classe.Grid_classe.Seletor_classe.text in main.Classes:
			self.root_widget.Dados_pessoais.Botao_classe.text = self.Grid_principal.Scroll_classe.Grid_classe.Seletor_classe.text
			self.root_widget.Dados_pessoais.Botao_classe.size[0] = len(self.root_widget.Dados_pessoais.Botao_classe.text) * 27
			
			self.root_widget.forca_inicial = self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_total.text
			self.root_widget.forca_final = str(int(self.root_widget.forca_inicial) + self.root_widget.forca_extra)
			self.root_widget.Valor_forca.text = self.root_widget.forca_final
			
			self.root_widget.destreza_inicial = self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_total.text
			self.root_widget.destreza_final = str(int(self.root_widget.destreza_inicial) + self.root_widget.destreza_extra)
			self.root_widget.Valor_destreza.text = self.root_widget.destreza_final
			
			self.root_widget.constituicao_inicial = self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_total.text
			self.root_widget.constituicao_final = str(int(self.root_widget.constituicao_inicial) + self.root_widget.constituicao_extra)
			self.root_widget.Valor_constituicao.text = self.root_widget.constituicao_final
			
			self.root_widget.inteligencia_inicial = self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_total.text
			self.root_widget.inteligencia_final =  str(int(self.root_widget.inteligencia_inicial) + self.root_widget.inteligencia_extra)
			self.root_widget.Valor_inteligencia.text = self.root_widget.inteligencia_final
			
			self.root_widget.sabedoria_inicial = self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_total.text
			self.root_widget.sabedoria_final = str(int(self.root_widget.sabedoria_inicial) + self.root_widget.sabedoria_extra)
			self.root_widget.Valor_sabedoria.text = self.root_widget.sabedoria_final
			
			self.root_widget.carisma_inicial = self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_total.text
			self.root_widget.carisma_final = str(int(self.root_widget.carisma_inicial) + self.root_widget.carisma_extra)
			self.root_widget.Valor_carisma.text = self.root_widget.carisma_final
			
			self.root_widget.forca_de_vontade_inicial = self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_total.text
			self.root_widget.forca_de_vontade_final = str(int(self.root_widget.forca_de_vontade_inicial) + self.root_widget.forca_de_vontade_extra)
			self.root_widget.Valor_forca_de_vontade.text = self.root_widget.forca_de_vontade_final
			
			self.root_widget.fe_inicial = self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_total.text
			self.root_widget.fe_final = str(int(self.root_widget.fe_inicial) + self.root_widget.fe_extra)
			self.root_widget.Valor_fe.text = self.root_widget.fe_final
			
			self.root_widget.sorte_inicial = self.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_total.text
			self.root_widget.sorte_final = str(int(self.root_widget.sorte_inicial) + self.root_widget.sorte_extra)
			self.root_widget.Valor_sorte.text = self.root_widget.sorte_final
		
			seletor = self.Grid_principal.Scroll_classe.Grid_classe.Seletor_classe
			
			lista_armas = [
			main.Classes[seletor.text]["Arma_1"],
			main.Classes[seletor.text]["Arma_2"],
			main.Classes[seletor.text]["Arma_3"]]
			
			if "---" in lista_armas:
				lista_armas.remove("---")
			
			index_armas = 1
			
			while True:
				if hasattr(self.root_widget, "arma_" + str(index_armas)):
					botao_arma_1 = getattr(self.root_widget, "arma_" + str(index_armas))
					if botao_arma_1.text not in lista_armas:
						if botao_arma_1.text in ["---", f"arma {index_armas}"]:
							if main.Classes[seletor.text]["Arma_1"] != '---':
								botao_arma_1.text = main.Classes[seletor.text]["Arma_1"]
						break
					else:
						index_armas += 1
				else:
						self.root_widget.adicionar_arma.dispatch('on_release')
			
			index_armas = 1					
																		
			while True:
				if hasattr(self.root_widget, "arma_" + str(index_armas)):
					botao_arma_2 = getattr(self.root_widget, "arma_" + str(index_armas))
					if botao_arma_2.text not in lista_armas:
						if botao_arma_2.text in ["---", f"arma {index_armas}"]:
							if main.Classes[seletor.text]["Arma_2"] != '---':
								botao_arma_2.text = main.Classes[seletor.text]["Arma_2"]
						break
					else:
						index_armas += 1
				else:
						self.root_widget.adicionar_arma.dispatch('on_release')
			
			index_armas = 1			
												
			while True:
				if hasattr(self.root_widget, "arma_" + str(index_armas)):
					botao_arma_3 = getattr(self.root_widget, "arma_" + str(index_armas))
					if botao_arma_3.text not in lista_armas:
						if botao_arma_3.text in ["---", f"arma {index_armas}"]:
							if main.Classes[seletor.text]["Arma_3"] != '---':
								botao_arma_3.text = main.Classes[seletor.text]["Arma_3"]
						break
					else:
						index_armas += 1
				else:
						self.root_widget.adicionar_arma.dispatch('on_release')
						
				
		
#			self.root_widget.arma_1.text = main.Classes[seletor.text]["Arma_1"]
#			self.root_widget.arma_2.text = main.Classes[seletor.text]["Arma_2"]
#			self.root_widget.arma_3.text = main.Classes[seletor.text]["Arma_3"]

			lista_magias = [
			main.Classes[seletor.text]["Magia_1"],
			main.Classes[seletor.text]["Magia_2"]
			]
			
			if "---" in lista_magias:
				lista_magias.remove("---")
			
			index_magias = 1
		
			

			while True:
				if hasattr(self.root_widget, "magia_" + str(index_magias)):
					botao_magia_1 = getattr(self.root_widget, "magia_" + str(index_magias))
					if botao_magia_1.text not in lista_magias:
						if botao_magia_1.text in ["---", f"magia {index_magias}"]:
							if main.Classes[seletor.text]["Magia_1"] != '---':
								botao_magia_1.text = main.Classes[seletor.text]["Magia_1"]
						break
					else:
						index_magias += 1
				else:
						self.root_widget.adicionar_magia.dispatch('on_release')
						
			while True:
				if hasattr(self.root_widget, "magia_" + str(index_magias)):
					botao_magia_2 = getattr(self.root_widget, "magia_" + str(index_magias))
					if botao_magia_2.text not in lista_magias:
						if botao_magia_2.text in ["---", f"magia {index_magias}"]:
							if main.Classes[seletor.text]["Magia_2"] != '---':
								botao_magia_2.text = main.Classes[seletor.text]["Magia_2"]
						break
					else:
						index_magias += 1
				else:
						self.root_widget.adicionar_magia.dispatch('on_release')

			
		
#			self.root_widget.magia_1.text = main.Classes[seletor.text]["Magia_1"]
#			self.root_widget.magia_2.text = main.Classes[seletor.text]["Magia_2"]
			
			index_item = 1
			
			while True:
				if hasattr(self.root_widget, "item_" + str(index_item)):
					botao_item = getattr(self.root_widget, "item_" + str(index_item))
					qtd = getattr(self.root_widget, "quantidade_" + str(index_item))
					if botao_item.text == "item " + str(index_item):
						if main.Classes[seletor.text]["Item"]["nome"] != "---":
							botao_item.text = main.Classes[seletor.text]["Item"]["nome"]
							qtd.text = main.Classes[seletor.text]["Item"]["quantidade"]
						break
					else:
						index_item += 1
				else:
					self.root_widget.botao_adicionar_item.dispatch('on_release')
			
			lista_equipamentos = [
			main.Classes[seletor.text]["Armadura"],
			main.Classes[seletor.text]["Equipamento"]
			]
			
			index_equipamento = 1
											
			while True:
				if hasattr(self.root_widget, "equipamento_" + str(index_item)):
					botao_equipamento_1 = getattr(self.root_widget, "equipamento_" + str(index_item))
					if botao_equipamento_1.text not in lista_equipamentos:
						if botao_equipamento_1.text in ["armadura " + str(index_item), "---"] :
							if main.Classes[seletor.text]["Armadura"] != "---":
								botao_equipamento_1.text = main.Classes[seletor.text]["Armadura"]
							break
					else:
						index_item += 1
				else:
					self.root_widget.adicionar_armadura.dispatch('on_release')
			
			index_equipamento = 1
											
			while True:
				if hasattr(self.root_widget, "equipamento_" + str(index_item)):
					botao_equipamento_2 = getattr(self.root_widget, "equipamento_" + str(index_item))
					if botao_equipamento_2.text not in lista_equipamentos:
						if botao_equipamento_2.text in ["armadura " + str(index_item), "---"] :
							if main.Classes[seletor.text]["Equipamento"] != "---":
								botao_equipamento_2.text = main.Classes[seletor.text]["Equipamento"]
							break
					else:
						index_item += 1
				else:
					self.root_widget.adicionar_armadura.dispatch('on_release')
				
		
			self.dismiss()
			self.root_widget.atualizar_vida_e_mana(self.root_widget.nivel, 0)
		
	def mudar_text_size_magia_e_equipamentos(self, instance, value):
		self.magias_e_equipamentos.text_size[0] = Window.width * 0.7
		self.magias_e_equipamentos.size[0] = Window.width * 0.7