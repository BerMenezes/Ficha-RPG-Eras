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

class Popup_raca(Popup):
	def __init__(self, root_widget, **kwargs):
		super(Popup_raca, self).__init__(**kwargs)
		self.root_widget = root_widget
		
		self.title = 'Escolha a raça de seu personaem'
		self.size_hint = [0.8, 0.9]
		
		self.Scroll_raca = ScrollView(
		do_scroll_x=False)
		
		self.Scroll_raca.Grid_raca = GridLayout(cols=1)
		self.Scroll_raca.Grid_raca.Seletor_raca = Spinner(
		size_hint_x = 1,
		size_hint_y = None,
		height = 75,
		text='clique aqui para selecionar sua raça',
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
		self.Scroll_raca.Grid_raca.Seletor_raca.values.sort()
		
		self.Scroll_raca.Grid_raca.add_widget(self.Scroll_raca.Grid_raca.Seletor_raca)
		self.Scroll_raca.add_widget(self.Scroll_raca.Grid_raca)
		self.add_widget(self.Scroll_raca)
		
		self.Scroll_raca.Grid_raca.Grid_atributos = GridLayout(
		cols=3,
		spacing=15,
		size_hint=[None, None]
		size=[(16*28) + (2*40) + (2*40) + (15*2), (9*75) + (8*15)]
		)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(Label(
		text='Força',
		size_hint=[None, None],
		size=[5*28, 75]))
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Valor_forca = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Valor_forca)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Select_forca = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=(
		'---',
		'+4',
		'+2',
		'-2',
		'-4'))
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Select_forca)
		
		
		
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(Label(
		text='Constituição',
		size_hint=[None, None],
		size=[12*28, 75]))
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Valor_constituicao = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Valor_constituicao)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Select_constituicao = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=(
		'---',
		'+4',
		'+2',
		'-2',
		'-4'))
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Select_constituicao)
		
	
		
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(Label(
		text='Destreza',
		size_hint=[None, None],
		size=[9*28, 75]))
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Valor_destreza = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Valor_destreza)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Select_destreza = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=(
		'---',
		'+4',
		'+2',
		'-2',
		'-4'))
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Select_destreza)
		
		
		
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(Label(
		text='Inteligência',
		size_hint=[None, None],
		size=[12*28, 75]))

		self.Scroll_raca.Grid_raca.Grid_atributos.Valor_inteligencia = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Valor_inteligencia)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Select_inteligencia = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=(
		'---',
		'+4',
		'+2',
		'-2',
		'-4'))
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Select_inteligencia)
		
		
		
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(Label(
		text='Sabedoria',
		size_hint=[None, None],
		size=[9*28, 75]))
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Valor_sabedoria = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Valor_sabedoria)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Select_sabedoria = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=(
		'---',
		'+4',
		'+2',
		'-2',
		'-4'))
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Select_sabedoria)
		
		
		
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(Label(
		text='Carisma',
		size_hint=[None, None],
		size=[7*28, 75]))
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Valor_carisma = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Valor_carisma)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Select_carisma = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=(
		'---',
		'+4',
		'+2',
		'-2',
		'-4'))
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Select_carisma)
		
		
		
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(Label(
		text='Força de Vontade',
		size_hint=[None, None],
		size=[16*28, 75]))
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Valor_forca_de_vontade = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Valor_forca_de_vontade)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Select_forca_de_vontade = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=(
		'---',
		'+4',
		'+2',
		'-2',
		'-4'))
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Select_forca_de_vontade)
		
		
		
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(Label(
		text='Fé',
		size_hint=[None, None],
		size=[2*28, 75]))
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Valor_fe = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Valor_fe)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Select_fe = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=(
		'---',
		'+4',
		'+2',
		'-2',
		'-4'))
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Select_fe)
		
	
		
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(Label(
		text='Sorte',
		size_hint=[None, None],
		size=[5*28, 75]))
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Valor_sorte = Label(
		text='0',
		size_hint=[None, None],
		size=[2*40, 75])
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Valor_sorte)
		
		self.Scroll_raca.Grid_raca.Grid_atributos.Select_sorte = Spinner(
		text='---',
		size_hint= [None, None],
		size=[2*40, 75],
		values=(
		'---',
		'+4',
		'+2',
		'-2',
		'-4'))
		self.Scroll_raca.Grid_raca.Grid_atributos.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos.Select_sorte)
		
		
		
		self.Scroll_raca.Grid_raca.add_widget(self.Scroll_raca.Grid_raca.Grid_atributos)