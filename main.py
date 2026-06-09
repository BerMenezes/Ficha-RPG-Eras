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

import popup_raca
import popup_sexo
import popup_classe
import popup_caminho
import popup_alterar
import popup_alterar_armadura
import popup_mostrar_item
import popup_rolar

Racas = {
	'clique aqui para selecionar sua raça': {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Basitin do Leste": {
        "Forca": 2,
        "Constituicao": -2,
        "Destreza": 4,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": -4,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Basitin do Oeste": {
        "Forca": -2,
        "Constituicao": 0,
        "Destreza": 4,
        "Inteligencia": 0,
        "Sabedoria": -4,
        "Carisma": 2,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Basitin do Norte": {
        "Forca": 0,
        "Constituicao": -4,
        "Destreza": 4,
        "Inteligencia": 0,
        "Sabedoria": 2,
        "Carisma": -2,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Keidran Lobo": {
        "Forca": 4,
        "Constituicao": 2,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": -2,
        "Carisma": -4,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Keidran Lobo da Neve": {
        "Forca": 4,
        "Constituicao": 0,
        "Destreza": 2,
        "Inteligencia": 0,
        "Sabedoria": 2,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": -4,
        "Coringa": False,
    },
    "Keidran Raposa": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 2,
        "Inteligencia": -2,
        "Sabedoria": -4,
        "Carisma": 4,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Keidran Cão": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": True,
    },
    "Keidran Tigre": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 4,
        "Inteligencia": -2,
        "Sabedoria": 2,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": -4,
        "Coringa": False,
    },
    "Keidran Tigre da Neve": {
        "Forca": -2,
        "Constituicao": 0,
        "Destreza": 4,
        "Inteligencia": 0,
        "Sabedoria": 2,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": -4,
        "Coringa": False,
    },
    "Keidran Leopardo da Neve": {
        "Forca": 0,
        "Constituicao": 2,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": -4,
        "Carisma": 4,
        "ForcaDeVontade": 0,
        "Fe": -2,
        "Sorte": 0,
        "Coringa": False,
    },
    "Keidran Lince": {
        "Forca": 2,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 4,
        "ForcaDeVontade": -4,
        "Fe": -2,
        "Sorte": 0,
        "Coringa": False,
    },
    "Keidran Leão": {
        "Forca": 2,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": -4,
        "Sabedoria": -2,
        "Carisma": 0,
        "ForcaDeVontade": 4,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Humano": {
        "Forca": 1,
        "Constituicao": 1,
        "Destreza": 1,
        "Inteligencia": 1,
        "Sabedoria": 1,
        "Carisma": 1,
        "ForcaDeVontade": 1,
        "Fe": 1,
        "Sorte": 1,
        "Coringa": False,
    },
    "Elfo": {
        "Forca": -2,
        "Constituicao": 0,
        "Destreza": 2,
        "Inteligencia": 0,
        "Sabedoria": 4,
        "Carisma": -4,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Elfo do Gelo": {
        "Forca": -4,
        "Constituicao": 0,
        "Destreza": 4,
        "Inteligencia": 0,
        "Sabedoria": 2,
        "Carisma": -2,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Gigante": {
        "Forca": 4,
        "Constituicao": 0,
        "Destreza": -4,
        "Inteligencia": -2,
        "Sabedoria": 2,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Súcubo": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 2,
        "Inteligencia": -2,
        "Sabedoria": 0,
        "Carisma": 4,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": -4,
        "Coringa": False,
    },
    "Imp": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": True,
    },
    "Doppleganger": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 2,
        "Sabedoria": 0,
        "Carisma": 4,
        "ForcaDeVontade": -4,
        "Fe": -2,
        "Sorte": 0,
        "Coringa": False,
    },
    "Lagarto": {
        "Forca": 0,
        "Constituicao": -4,
        "Destreza": -2,
        "Inteligencia": 0,
        "Sabedoria": 2,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 4,
        "Sorte": 0,
        "Coringa": False,
    },
    "Kobold": {
        "Forca": -4,
        "Constituicao": 0,
        "Destreza": 2,
        "Inteligencia": 4,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": -2,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Sarjhen": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 2,
        "Inteligencia": 0,
        "Sabedoria": -2,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": -4,
        "Sorte": 4,
        "Coringa": False,
    },
    "Equiano": {
        "Forca": 4,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": -2,
        "Sabedoria": 0,
        "Carisma": -4,
        "ForcaDeVontade": 0,
        "Fe": 2,
        "Sorte": 0,
        "Coringa": False,
    },
    "Orcino": {
        "Forca": 2,
        "Constituicao": 4,
        "Destreza": 0,
        "Inteligencia": -4,
        "Sabedoria": 0,
        "Carisma": -2,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Drule": {
        "Forca": 2,
        "Constituicao": -4,
        "Destreza": 4,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": -2,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Joffyn": {
        "Forca": -4,
        "Constituicao": 0,
        "Destreza": 4,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 2,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Skrat": {
        "Forca": -4,
        "Constituicao": 4,
        "Destreza": 2,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": -2,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
    "Hiena": {
        "Forca": 4,
        "Constituicao": 0,
        "Destreza": 2,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": -2,
        "ForcaDeVontade": -4,
        "Fe": 0,
        "Sorte": 0,
        "Coringa": False,
    },
}

Classes = {
    "Guerreiro": {
        "Forca": 4,
        "Constituicao": 2,
        "Destreza": 2,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Arma_1": "Machado Grande",
        "Arma_2": "---",
        "Arma_3": "---",
        "Magia_1": "---",
        "Magia_2": "---",
        "Armadura": "Armadura completa de pele",
        "Equipamento": "Escudo de madeira",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    "Mago": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 4,
        "Sabedoria": 2,
        "Carisma": 0,
        "ForcaDeVontade": 2,
        "Fe": 0,
        "Sorte": 0,
        "Arma_1": "Cajado de iniciante",
        "Arma_2": "Adaga",
        "Arma_3": "---",
        "Magia_1": "Disparo mágico",
        "Magia_2": "---",
        "Armadura": "Roupa de acadêmico",
        "Equipamento": "---",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    "Ladrão": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 4,
        "Inteligencia": 0,
        "Sabedoria": 2,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 2,
        "Arma_1": "Espada custa",
        "Arma_2": "Adaga",
        "Arma_3": "---",
        "Magia_1": "---",
        "Magia_2": "---",
        "Armadura": "Traje esfarrapado",
        "Equipamento": "---",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    "Cavaleiro": {
        "Forca": 4,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": 2,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 2,
        "Sorte": 2,
        "Arma_1": "Espada longa de ferro",
        "Arma_2": "---",
        "Arma_3": "---",
        "Magia_1": "Lança elétrica",
        "Magia_2": "---",
        "Armadura": "Armadura completa de cavaleiro",
        "Equipamento": "Escudo de ferro",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    "Clérigo": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": 1,
        "Carisma": 0,
        "ForcaDeVontade": 1,
        "Fe": 4,
        "Sorte": 0,
        "Arma_1": "Maça de ferro",
        "Arma_2": "---",
        "Arma_3": "---",
        "Magia_1": "Cura Simples",
        "Magia_2": "Imbuir lâmina com luz",
        "Armadura": "Traje de clérigo",
        "Equipamento": "Escudo de corinthias",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    "Arqueiro": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 4,
        "Inteligencia": 2,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 2,
        "Arma_1": "Arco Longo",
        "Arma_2": "Espada curta",
        "Arma_3": "---",
        "Magia_1": "Rastrear",
        "Magia_2": "---",
        "Armadura": "Armadura de Pele",
        "Equipamento": "---",
        "Item": {
        "nome": "Flechas de madeira",
        "quantidade": "20"
        }
    },
    "Acrobata": {
        "Forca": 2,
        "Constituicao": 2,
        "Destreza": 4,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 2,
        "Arma_1": "Bastão de madeira",
        "Arma_2": "Adaga",
        "Arma_3": "---",
        "Magia_1": "Fortalecer destreza",
        "Magia_2": "---",
        "Armadura": "Traje leve",
        "Equipamento": "---",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    "Criada": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 4,
        "ForcaDeVontade": 0,
        "Fe": 2,
        "Sorte": 2,
        "Arma_1": "Concha de criada",
        "Arma_2": "Vassoura de criada",
        "Arma_3": "---",
        "Magia_1": "Limpar Ambiente",
        "Magia_2": "---",
        "Armadura": "Traje de empregada",
        "Equipamento": "---",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    "Mercenário": {
        "Forca": 4,
        "Constituicao": 0,
        "Destreza": 2,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 2,
        "Arma_1": "Espadas duplas",
        "Arma_2": "---",
        "Arma_3": "---",
        "Magia_1": "---",
        "Magia_2": "---",
        "Armadura": "Traje de Mercenário",
        "Equipamento": "Escudo de madeira",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    "Assassino Aracano": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 2,
        "Inteligencia": 4,
        "Sabedoria": 2,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 2,
        "Arma_1": "Adaga",
        "Arma_2": "---",
        "Arma_3": "---",
        "Magia_1": "Fúria",
        "Magia_2": "Dardo de fogo",
        "Armadura": "Traje de Mercenário",
        "Equipamento": "Escudo de madeira",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    "Peladão": {
        "Forca": 0,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Arma_1": "Porrete",
        "Arma_2": "---",
        "Arma_3": "---",
        "Magia_1": "Fúria",
        "Magia_2": "Dardo de fogo",
        "Armadura": "Tanguinha",
        "Equipamento": "Escudo de tábua de madeira",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    },
    'selecione a classe do seu personagem': {
    "Forca": 0,
        "Constituicao": 0,
        "Destreza": 0,
        "Inteligencia": 0,
        "Sabedoria": 0,
        "Carisma": 0,
        "ForcaDeVontade": 0,
        "Fe": 0,
        "Sorte": 0,
        "Arma_1": "---",
        "Arma_2": "---",
        "Arma_3": "---",
        "Magia_1": "---",
        "Magia_2": "---",
        "Armadura": "---",
        "Equipamento": "---",
        "Item": {
        "nome": "---",
        "quantidade": "---"
        }
    }
}

Armas = {
    "Cajado de iniciante": {
        "descricao": "Reduz custo de mana apara conjuração de magias"
    },
    "Espadas duplas": {
        "descricao": "Arma dupla"
    },
    "---": {
    "descricao":"---"
    },
    "Machhado Grande":  {
						"nome": "Machado Grande",
						"descricao": "Um machado que e grande de ferro, geralmente utilizado como ferramenta, adaptada paracombate. Arga geralemente utilizadas por pessos que não possuem dinheiro para comprar uma arma, geralmente camponeses. Empunhado comas das mãos",
						"teste": "Destreza",
						"dano": "'1d30+Força",
						"dano minimo": "10" }
}
Magias = {
	"---": {
		"descricao": "---"
	},
    "Disparo mágico": {
        "descricao": "Conjura um arpão feito de mana pura capaz de causar dano"
    },
    "Lança elétrica": {
        "descricao": "Conjura uma lança feita de raios capaz de atordoar inimigos e causar dano",
        "tipo": "Milagre"
    },
    "Fúria": {
        "descricao": "Faz o alvo atacar qualquer um próximo"
    }
}

Armaduras = {
	"---": {
	"descricao": "---"},
    "Roupa de acadêmico": {
        "descricao": "+2 de inteligência"
    },
    "Traje de clérigo": {
        "descricao": "+5 de fé"
    },
    "Armadura completa de pele": {
		"nome": "Armadura completa de pele",
		"descricao": "Armadura feita de pele de animais, geralemnte sendo de lobos, cervos cavalos, coelhos ou rapozas perfeita para o frio.\n\nDá 10% de resistência ao frio ",
		"slot": "Corpo",
		"armadura": "100",
		"vida": "0",
		"mana": "0",
		"forca": "0",
		"constituicao": "0",
		"destreza": "0",
		"inteligencia": "0",
		"sabedoria": "0",
		"carisma": "0",
		"forca de vontade": "0",
		"fe": "0",
		"sorte": "0"}
}

Caminhos = [
{"nome": "Caminho da força",
"vida inicial": 72,
"vida por nível": 5,
"mana inicial": 22,
"mana por nível": 2},
{"nome": "Caminho da magia",
"vida inicial": 22,
"vida por nível": 2,
"mana inicial": 72,
"mana por nível": 5},
{"nome": "Caminho misto",
"vida inicial": 22,
"vida por nível": 5,
"mana inicial": 22,
"mana por nível": 5}
]

Armas_estilo_tormenta = {
"adaga": {
"dano": "1d4",
"critico": "19",
"alcanse": "curto",
"tipo": "perfuração"
},
"espada curta": {
"dano": "1d6",
"critico": "19",
"alcanse": "---",
"tipo": "perfuração"
},
"foice": {
"dano": "1d6",
"critico": "x3",
"alcanse": "---",
"tipo": "corte"},
"clava": {
"dano": "1d6",
"critico": "x2",
"alcanse": "---",
"tipo": "impacto"},
"lança": {
"dano": "1d6",
"critico": "x2",
"alcanse": "curto",
"tipo": "perfuração"},
"maça": {
"dano": "1d8",
"critico": "x2",
"alcanse": "---",
"tipo": "impacto"},
"Bordão": {
"dano": "1d6",
"critico": "x2",
"alcanse": "---",
"tipo": "impacto"},
"pique": {
"dano": "1d8",
"critico": "x2",
"alcanse": "---",
"tipo": "perfuração"},
"tacape": {
"dano": "1d10",
"critico": "x2",
"alcanse": "---",
"tipo": "impacto"},
"azagaia": {
"dano": "1d6",
"critico": "x2",
"alcanse": "médio",
"tipo": "perfuração"},
"besta leve": {
"dano": "1d8",
"critico": "19",
"alcanse": "médio",
"tipo": "perfuração"},
"funda": {
"dano": "1d4",
"critico": "x2",
"alcanse": "médio",
"tipo": "impacto"},
"arco curto": {
"dano": "1d6",
"critico": "x3",
"alcanse": "médio",
"tipo": "perfuração"},
"machadinha": {
"dano": "1d6",
"critico": "x3",
"alcanse": "curto",
"tipo": "corte"},
"cimitarra": {
"dano": "1d6",
"critico": "18",
"alcanse": "---",
"tipo": "corte"},
"espada longa": {
"dano": "1d8",
"critico": "19",
"alcanse": "---",
"tipo": "corte"},
"florete": {
"dano": "1d6",
"critico": "18",
"alcanse": "---",
"tipo": "perfuração"},
"machado de batalha": {
"dano": "1d8",
"critico": "x3",
"alcanse": "---",
"tipo": "corte"},
"mangual": {
"dano": "1d8",
"critico": "x2",
"alcanse": "---",
"tipo": "impacto"},
"martelo de guerra": {
"dano": "1d8",
"critico": "x3",
"alcanse": "---",
"tipo": "impacto"},
"": {
"dano": "",
"critico": "",
"alcanse": "",
"tipo": ""}
}


class Popup_input_nome(Popup):
	def __init__(self, root_widget, **kwargs):
        	super(Popup_input_nome, self).__init__(**kwargs)
        	self.root_widget = root_widget
        	self.title = "Digite o  nome de seu personagem aqui"
        	self.size_hint_x = 0.8
        	self.size_hint_y = None
        	self.height = 350
        		
        	self.Grid_nome = GridLayout(
        	cols = 1)
        	
        	self.Grid_nome.Campo_nome = TextInput(
        	size_hint_x=1,
        	size_hint_y=None,
        	height=75,
        	multiline = False)
        	
        	self.Grid_nome.add_widget(self.Grid_nome.Campo_nome)
        	self.add_widget(self.Grid_nome)
        	self.Grid_nome.Botoes = StackLayout(
        	orientation='rl-tb',
        	spacing=25,
        	padding=[0, 25, 0, 0])
        	
        	self.Grid_nome.Botoes.Confirmar = Button(
        	text='Comfirmar',
        	size_hint=[None, None],
        	size=[250, 75],
        	on_release=self.mudar_texto_botao_nome)
        	
        	self.Grid_nome.Botoes.Cancelar = Button(
        	text='Cancelar',
        	size_hint=[None, None],
        	size=[250, 75],
        	on_release=self.dismiss)
        	
        	self.Grid_nome.Botoes.add_widget(self.Grid_nome.Botoes.Confirmar)
        	self.Grid_nome.Botoes.add_widget(self.Grid_nome.Botoes.Cancelar)
        	self.Grid_nome.add_widget(self.Grid_nome.Botoes)
        	
	def mudar_texto_botao_nome(self, instance):
		botao_alvo = self.root_widget.Dados_pessoais.Botao_nome
		botao_alvo.text = self.Grid_nome.Campo_nome.text
		self.dismiss()
		botao_alvo.size_hint = [None, None]
		botao_alvo.size = [len(botao_alvo.text) * 30, 75]
		


	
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
				

class Avisos(Popup):
		def __init__(self, root_widget, **kwargs):
			super(Avisos, self).__init__(**kwargs)
			
			self.title = 'AVISO!'
			self.size_hint_x = 0.9
			self.size_hint_y = None
			self.height = 750
			self.grid_exterior = GridLayout(
			cols = 1)
			self.add_widget(self.grid_exterior)
			self.conteudo = Label(
			text_size = [int(Window.width * 0.8), None])
			self.grid_exterior.add_widget(self.conteudo)
			self.stack_botao = StackLayout(
			size_hint_x = 1,
			size_hint_y = None,
			height = 100,
			padding = [0, 25, 0, 0],
			orientation = 'rl-tb')
			self.ok = Button(
			text = 'OK',
			size_hint = [None, None],
			size = [200, 75],
			on_release = self.dismiss)
			
			self.stack_botao.add_widget(self.ok)
			self.grid_exterior.add_widget(self.stack_botao)
			Window.bind(size = self.atualizar_text_size)
		
		def atualizar_text_size(self, instance, value):
			self.conteudo.text_size[0] = int(Window.width * 0.8)

class RootWidget(ScrollView):
        def __init__(self, **kwargs):
        	super(RootWidget, self).__init__(**kwargs)
        	
        	self.popup_sexo_personagem = popup_sexo.Popup_input_sexo(root_widget=self)
        	self.popup_raca_personagem = popup_raca.Popup_raca(root_widget=self)
        	self.popup_classe_personagem = popup_classe.Popup_classe(root_widget=self)
        	self.popup_caminho = popup_caminho.Popup_caminho(root_widget=self)
        	self.popup_avisos = Avisos(root_widget = self)
        	self.popup_alterar = popup_alterar.popup_alterar(root_widget = self)
        	self.popup_alterar_armadura = popup_alterar_armadura.popup_alterar_armadura(root_widget = self)
        	self.popup_mostrar_item = popup_mostrar_item.popup_mostrar_item(root_widget = self)
        	self.popup_rolar = popup_rolar.popup_rolar(root_widget = self)
        	
        	self.cols = 1
        	self.grid_principal = GridLayout(
        	cols = 1,
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 3000)
        	self.add_widget(self.grid_principal)
        	
        	self.grid_principal.add_widget(Label(text='Ficha RPG Eras',
        	font_size=100,
        	size_hint_x=1,
        	size_hint_y=None,
        	height=150))
        	
        	self.Dados_pessoais = StackLayout(
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 175)
        	self.Dados_pessoais.Botao_nome = Button(text='Nome do personagem',
        	size_hint=[None, None],
        	size=[500, 75],
        	on_release=Popup_input_nome(root_widget=self).open)
        	
        	self.Dados_pessoais.add_widget(self.Dados_pessoais.Botao_nome)
        	self.grid_principal.add_widget(self.Dados_pessoais)
        	
        	self.Dados_pessoais.add_widget(Label(
        	text=', ',
        	size_hint=[None, None],
        	size=[25, 75]))
        	
        	self.Dados_pessoais.Botao_sexo = Button(
        	text='sexo do personagem',
        	size_hint=[None, None],
        	size=[500, 75],
        	on_release=self.popup_sexo_personagem.open)
        	
        	self.Dados_pessoais.add_widget(self.Dados_pessoais.Botao_sexo)
        	
        	self.Dados_pessoais.add_widget(Label(
        	text=', ',
        	size_hint=[None, None],
        	size=[25, 75]))
        	
        	self.Dados_pessoais.Botao_raca = Button(
        	text='raça do personagem',
        	size_hint=[None, None],
        	size=[500, 75],
        	)
        	
        	self.Dados_pessoais.Botao_raca.bind(on_release=self.abrir_tela_raca)
        	
        	self.Dados_pessoais.add_widget(self.Dados_pessoais.Botao_raca)
        	
        	self.Dados_pessoais.add_widget(Label(
        	text=', ',
        	size_hint=[None, None],
        	size=[25, 75]))
        	
        	self.Dados_pessoais.Botao_classe = Button(
        	text='classe do personagem',
        	size_hint=[None, None],
        	size=[500, 75]
        	)
        	
        	self.Dados_pessoais.Botao_classe.bind(on_release=self.abrir_tela_classe)
        	
        	self.Dados_pessoais.add_widget(self.Dados_pessoais.Botao_classe)
        	
        	self.Tabela_atributos = GridLayout(
        	cols=2,
        	size_hint=[None, None],
        	size=[(16*27)+(30*2), (76*9)])
        	
        	self.Grid_dados_numericos = GridLayout(
        	cols=2,
        	size_hint_x=1,
        	size_hint_y=None,
        	height=(9*76))
        	
        	self.grid_principal.add_widget(self.Grid_dados_numericos)
        	
        	self.Grid_dados_numericos.add_widget(self.Tabela_atributos)
        	
        	self.Stack_atributos_derivados = StackLayout(
        	padding=[25, 0, 0, 0],
        	spacing = 25)
        	
        	self.Botao_caminho = Button(
        	text='Escolha seu caminho',
        	size_hint=[None, None],
        	size=[20*26, 75],
        	on_release=self.abrir_popup_caminho)
        	
        	self.Stack_atributos_derivados.add_widget(self.Botao_caminho)
        	
        	
        	self.Grid_dados_numericos.add_widget(self.Stack_atributos_derivados)
        	self.Grid_vida = GridLayout(
        	cols=2,
        	size_hint=[None, None],
        	size=[(11*26) + (3*32), (2*76)])
        	
        	self.Stack_atributos_derivados.add_widget(
        	self.Grid_vida)
        	
        	self.Stack_atributos_derivados.add_widget(
        	Label(
        	text=' ',
        	size_hint=[None, None],
        	size=[60,75]))
        	
        	self.Grid_vida.add_widget(
        	Label(
        	text='Vida máxima:',
        	size_hint=[None, None],
        	size=[(11*26), 75]))
        	
        	self.Vida_maxima = Label(
        	text='100',
        	size_hint=[None, None],
        	size=[(32*3), 75])
        	
        	self.Grid_vida.add_widget(
        	self.Vida_maxima)
        	
        	self.Grid_vida.add_widget(
        	Label(
        	text='Vida Atual:',
        	size_hint=[None, None],
        	size=[(11*26), 75]))
        	
        	self.Vida_atual = TextInput(
        	size_hint=[None, None],
        	size=[(32*3), 75],
        	input_filter='int',
        	multiline = False)
        	
        	self.Grid_vida.add_widget(
        	self.Vida_atual)
        	
        	self.Grid_mana = GridLayout(
        	cols=2,
        	size_hint=[None, None],
        	size=[(32*3)+(11*26), (76*2)])
  
        	self.Stack_atributos_derivados.add_widget(
        	self.Grid_mana)
        	
        	self.Grid_mana.add_widget(
        	Label(
        	text='Mana máxima:',
        	size_hint=[None, None],
        	size=[(11*26), 75]))
        	
        	self.Mana_maxima = Label(
        	text='100',
        	size_hint=[None, None],
        	size=[(32*3), 75])
        	
        	self.Grid_mana.add_widget(
        	self.Mana_maxima)
        	
        	self.Grid_mana.add_widget(
        	Label(
        	text='Mana Atual:',
        	size_hint=[None, None],
        	size=[(11*26), 75]))
        	
        	self.Mana_atual = TextInput(
        	size_hint=[None, None],
        	size=[(32*3), 75],
        	multiline = False)
        	
        	self.Grid_mana.add_widget(
        	self.Mana_atual )
        	
        	self.Stack_atributos_derivados.add_widget(
        	Label(
        	text=' ',
        	size_hint=[None, None],
        	size=[60, 75]))
        	
        	self.Grid_Armadura = GridLayout(
        	cols=2,
        	size_hint=[None, None],
        	size=[(8*26)+(3*32), 75])
        	
        	self.Stack_atributos_derivados.add_widget(
        	self.Grid_Armadura)
        	
        	self.Grid_Armadura.add_widget(
        	Label(
        	text='Armadura:',
        	size_hint=[None, None],
        	size=[(8*26), 75]))
        	
        	self.Armadura = Label(
        	text='100',
        	size_hint=[None, None],
        	size=[(32*3), 75])
        	
        	self.Grid_Armadura.add_widget(
        	self.Armadura)
        	
        	
        	self.Tabela_atributos.add_widget(
        	Button(
        	text='Força',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(27*16),
        	height=75,
        	on_release = lambda instance: self.abrir_rolar(instance, "1d100-Força")))
        	
        	self.Valor_forca = Label(
        	text='0',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(30*2),
        	height=75
        	)
        	
        	self.Tabela_atributos.add_widget(
        	self.Valor_forca)
        	
        	self.Tabela_atributos.add_widget(
        	Button(
        	text='Constituição',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(27*16),
        	height=75,
        	on_release = lambda instance: self.abrir_rolar(instance, "1d100-Constituição")))
        	
        	self.Valor_constituicao = Label(
        	text='0',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(30*2),
        	height=75)
        	
        	self.Tabela_atributos.add_widget(
        	self.Valor_constituicao)
        	
        	self.Tabela_atributos.add_widget(
        	Button(
        	text='Destreza',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(27*16),
        	height=75,
        	on_release = lambda instance: self.abrir_rolar(instance, "1d100-Destreza")))
        	
        	self.Valor_destreza = Label(
        	text='0',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(30*2),
        	height=75)
        	
        	self.Tabela_atributos.add_widget(
        	self.Valor_destreza)
        	
        	self.Tabela_atributos.add_widget(
        	Button(
        	text='Inteligência',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(27*16),
        	height=75,
        	on_release = lambda instance: self.abrir_rolar(instance, "1d100-Inteligência")))
        	
        	self.Valor_inteligencia = Label(
        	text='0',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(30*2),
        	height=75)
        	
        	self.Tabela_atributos.add_widget(
        	self.Valor_inteligencia)
        	
        	self.Tabela_atributos.add_widget(
        	Button(
        	text='Sabedoria',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(27*16),
        	height=75,
        	on_release = lambda instance: self.abrir_rolar(instance, "1d100-Sabedoria")))
        	
        	self.Valor_sabedoria = Label(
        	text='0',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(30*2),
        	height=75)
        	
        	self.Tabela_atributos.add_widget(
        	self.Valor_sabedoria)
        	
        	self.Tabela_atributos.add_widget(
        	Button(
        	text='Carisma',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(27*16),
        	height=75,
        	on_release = lambda instance: self.abrir_rolar(instance, "1d100-Carisma")))
        	
        	self.Valor_carisma = Label(
        	text='0',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(30*2),
        	height=75)
        	
        	self.Tabela_atributos.add_widget(
        	self.Valor_carisma)
        	
        	self.Tabela_atributos.add_widget(
        	Button(
        	text='Força de vontade',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(27*16),
        	height=75,
        	on_release = lambda instance: self.abrir_rolar(instance, "1d100-Força de vontade")))
        	
        	self.Valor_forca_de_vontade = Label(
        	text='0',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(30*2),
        	height=75)
        	
        	self.Tabela_atributos.add_widget(
        	self.Valor_forca_de_vontade)
        	
        	self.Tabela_atributos.add_widget(
        	Button(
        	text='Fé',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(27*16),
        	height=75,
        	on_release = lambda instance: self.abrir_rolar(instance, "1d100-Fé")))
        	
        	self.Valor_fe = Label(
        	text='0',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(30*2),
        	height=75)
        	
        	self.Tabela_atributos.add_widget(
        	self.Valor_fe)
        	
        	self.Tabela_atributos.add_widget(
        	Button(
        	text='Sorte',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(27*16),
        	height=75,
        	on_release = lambda instance: self.abrir_rolar(instance, "1d100-Sorte")))
        	
        	self.Valor_sorte = Label(
        	text='0',
        	size_hint_x=None,
        	size_hint_y=None,
        	width=(30*2),
        	height=75)
        	
        	self.Tabela_atributos.add_widget(
        	self.Valor_sorte)
        	
        	self.grid_nivel = GridLayout(
        	cols = 4,
        	size_hint_x = None,
        	size_hint_y = None,
        	height = 75)
        	
        	self.label_nivel = Label(
        	text = 'Nível: ',
        	size_hint_x = None,
        	size_hint_y = 1)
        	
        	self.grid_nivel.add_widget(self.label_nivel)
        	
        	self.botao_menos_nivel = Button(
        	text = '—',
        	size_hint_x = None,
        	size_hint_y = 1,
        	on_release = self.descer_nivel)
        	
        	self.grid_nivel.add_widget(self.botao_menos_nivel)
        	
        	self.nivel = Label(
        	text = '1',
        	size_hint_x = None,
        	size_hint_y = 1)
        	
        	self.nivel.bind(text = self.atualizar_vida_e_mana)
        	
        	self.grid_nivel.add_widget(self.nivel)
        	
        	self.botao_mais_nivel = Button(
        	text = '+',
        	size_hint_x = None,
        	size_hint_y = 1,
        	on_release = self.subir_nivel)
        	
        	self.grid_nivel.add_widget(self.botao_mais_nivel)
        	
        	self.grid_nivel.width = 400
        	
        	self.Stack_atributos_derivados.add_widget(self.grid_nivel)
        	
        	self.grid_seguinte = GridLayout(
        	cols = 2,
        	padding = [0, 25, 0, 0])
        	
        	self.grid_principal.add_widget(self.grid_seguinte)
        	
        	self.grid_armas = GridLayout(
        	cols = 2,
        	size_hint_x = 1,
        	size_hint_y = 1,
        	padding = [0, 0, 15, 0])
        	
        	self.ancora_armas = AnchorLayout(
        	anchor_x = 'center',
        	anchor_y = 'top')
        	
        	self.grid_seguinte.add_widget(self.ancora_armas)
        	
        	self.ancora_armas.add_widget(self.grid_armas)
        	
        	self.grid_armas.add_widget(Label(
        	text = "[b]Armas[/b]",
        	markup = True,
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 100,
        	padding = [0, 25, 0, 0]))
        	
        	self.grid_armas.add_widget(Label(
        	size_hint_x = None,
        	size_hint_y = None,
        	height = 75))
        	
        	self.arma_1 = Button(
        	text = 'arma 1',
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	on_release = self.abrir_mostrar_item)
        	
        	self.grid_armas.add_widget(self.arma_1)
        	
        	self.editar_arma_1 = Button(
        	text = '...',
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = lambda instance: self.abrir_popup_alterar(instance, "arma_1", 'grid_armas', 'editar_arma_1', ""))
        	
        	self.grid_armas.add_widget(self.editar_arma_1)
        	
        	self.arma_2 = Button(
        	text = 'arma 2',
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	on_release = self.abrir_mostrar_item)
        	
        	self.editar_arma_2 = Button(
        	text = '...',
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = lambda instance: self.abrir_popup_alterar(instance, "arma_2", 'grid_armas', 'editar_arma_2', ""))
        	
        	self.grid_armas.add_widget(self.arma_2)
        	
        	self.grid_armas.add_widget(self.editar_arma_2)
        	
        	self.arma_3 = Button(
        	text = 'arma 3',
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	on_release = self.abrir_mostrar_item)
        	
        	self.grid_armas.add_widget(self.arma_3)
        	
        	self.grid_armas.size_hint_y = None
        	
        	self.editar_arma_3 = Button(
        	text = '...',
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = lambda instance: self.abrir_popup_alterar(instance, "arma_3", 'grid_armas', 'editar_arma_3', ""))
        	
        	self.grid_armas.add_widget(self.editar_arma_3)
        	
        	self.adicionar_arma = Button(
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	text = '+',
        	on_release = lambda instance: self.adicionar_arma_ou_magia(instance, 'arma'))
        	
        	self.grid_armas.add_widget(self.adicionar_arma)
        	
        	self.grid_armas.height = (math.ceil(len(self.grid_armas.children) / 2) * 75) + 25
        	
        	self.grid_armas.bind(children = self.atualizar_altura_grid)
        	
        	self.grid_magias = GridLayout(
        	cols=2,
        	size_hint_x = 1,
        	size_hint_y = 1,
        	padding = [15, 0, 0, 0])
        	
        	self.ancora_magias = AnchorLayout(
        	anchor_x = "center",
        	anchor_y = "top")
        	
        	self.grid_seguinte.add_widget(self.ancora_magias)
        	
        	self.ancora_magias.add_widget(self.grid_magias)
          
        	self.grid_magias.add_widget(Label(
        	text = "[b]Magias[/b]",
        	markup = True,
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 100,
        	padding = [0, 25, 0, 0]))
        	
        	self.grid_magias.add_widget(Label(
        	size_hint_x = None,
        	size_hint_y = None,
        	height = 75))
        	
        	self.magia_1 = Button(
        	text = 'magia 1',
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	on_release = self.abrir_mostrar_item)
        	
        	self.grid_magias.add_widget(self.magia_1)
        	
        	self.editar_magia_1 = Button(
        	text = '...',
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = lambda instance: self.abrir_popup_alterar(instance, "magia_1", 'grid_magias', 'editar_magia_1', ""))
        	
        	self.grid_magias.add_widget(self.editar_magia_1)
        	
        	self.magia_2 = Button(
        	text = 'magia 2',
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	on_release = self.abrir_mostrar_item)
        	
        	self.grid_magias.add_widget(self.magia_2)
        	
        	self.editar_magia_2 = Button(
        	text = '...',
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = lambda instance: self.abrir_popup_alterar(instance, "magia_2", 'grid_magias', 'editar_magia_2', ""))
        	
        	self.grid_magias.add_widget(self.editar_magia_2)
        	
        	self.magia_3 = Button(
        	text = 'magia 3',
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	on_release = self.abrir_mostrar_item)
        	
        	self.grid_magias.add_widget(self.magia_3)
        	
        	self.editar_magia_3 = Button(
        	text = '...',
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = lambda instance: self.abrir_popup_alterar(instance, "magia_3", 'grid_magias', 'editar_magia_3', ""))
        	
        	self.adicionar_magia = Button(
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	text = '+',
        	on_release = lambda instance: self.adicionar_arma_ou_magia(instance, 'magia'))
        	
        	self.grid_magias.add_widget(self.editar_magia_3)
        	
        	self.grid_magias.add_widget(self.adicionar_magia)
        	
        	self.grid_magias.size_hint_y = None
        	self.grid_magias.height = (math.ceil(len(self.grid_magias.children) / 2) * 75) + 25
        	
        	self.grid_magias.bind(children = self.atualizar_altura_grid)
        	
        	self.grid_seguinte.size_hint_y = None
        	self.grid_seguinte.height = max(self.grid_armas.height, self.grid_magias.height)
        	
        	self.grid_armadura = GridLayout(
        	cols = 3)
        	
        	self.grid_principal.add_widget(self.grid_armadura)
        	
        	self.grid_armadura.add_widget(Label(
        	text = "[b]Equipamentos[/b]",
        	markup = True,
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 100,
        	padding = [0, 25, 0, 0]))
        	
        	self.grid_armadura.add_widget(Label(
        	size_hint_x = None,
        	size_hint_y = None,
        	height = 75))
        	
        	self.grid_armadura.add_widget(Label(
        	size_hint_x = None,
        	size_hint_y = None,
        	height = 75))
        	
        	self.equipamento_1 = Button(
        	text = "armadura 1",
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	on_release = self.abrir_mostrar_item)
        	
        	self.grid_armadura.add_widget(self.equipamento_1)
        	
        	self.ckbx_armadura_1 = CheckBox(
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = self.contar_dedos_marcados)
        	
        	self.grid_armadura.add_widget(self.ckbx_armadura_1)
        	
        	self.editar_armadura_1 = Button(
        	text = "...",
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = lambda instance: self.abrir_editar_armadura(instance, "equipamento_1", "ckbx_armadura_1", "editar_armadura_1"))
        	
        	self.grid_armadura.add_widget(self.editar_armadura_1)
        	
        	self.adicionar_armadura = Button(
        	text = "+",
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	on_release = self.funcao_adicionar_armadura)
        	
        	self.grid_armadura.add_widget(self.adicionar_armadura)
        	
        	self.grid_armadura.size_hint_y = None
        	self.grid_armadura.height = (math.ceil(len(self.grid_armadura.children) / 3) * 75) +25
        	
        	self.grid_armadura.bind(children = self.atualizar_altura_grid)
        	
        	self.grid_itens = GridLayout(
        	cols = 3,
        	size_hint_x = 1,
        	size_hint_y = None)
        	
        	self.grid_principal.add_widget(self.grid_itens)
        	
        	self.grid_itens.add_widget(Label(
        	text = '[b]Invetário[/b]',
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 100,
        	markup = True,
        	padding = [0,  25, 0, 0]))
        	
        	self.grid_itens.add_widget(Label(
        	size_hint_x = None,
        	size_hint_y = None,
        	size = [75, 75]))
        	
        	self.grid_itens.add_widget(Label(
        	size_hint_x = None,
        	size_hint_y = None,
        	size = [75, 75]))
        	
        	self.item_1 = Button(
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	text = "item 1",
        	on_release = self.abrir_mostrar_item)
        	
        	self.grid_itens.add_widget(self.item_1)
        	
        	self.quantidade_1 = TextInput(
        	multiline = False,
        	size_hint = [None, None],
        	size = [100, 75],
        	)
        	
        	self.grid_itens.add_widget(self.quantidade_1)
        	
        	self.editar_item_1 = Button(
        	text = "...",
        	size_hint = [None,  None],
        	size = [75, 75],
        	on_release = lambda instance: self.abrir_popup_alterar(instance, "item_1", "grid_itens", "editar_item_1", "quantidade_1"))
        	
        	self.grid_itens.add_widget(self.editar_item_1)
        	
        	self.botao_adicionar_item = Button(
        	text = "+",
        	size_hint_y = None,
        	height = 75,
        	on_release = self.adicionar_item)
        	
        	self.grid_itens.add_widget(self.botao_adicionar_item)
        	
        	self.grid_itens.size_hint_y = None
        	self.grid_itens.height = (math.ceil(len(self.grid_itens.children) / 3) * 75) +25
        	
        	###
        	
        	self.forca_raca ='0'
        	self.destreza_raca = '0'
        	self.constituicao_raca = '0'
        	self.inteligencia_raca = '0'
        	self.sabedoria_raca = '0'
        	self.carisma_raca ='0'
        	self.forca_de_vontade_raca = '0'
        	self.fe_raca = '0'
        	self.sorte_raca = '0'
        	
        	self.raca_raca = 'clique aqui para selecionar sua raça'
        	
        	self.classe = 'selecione a classe do seu personagem'
        	self.dados_forca = ''
        	self.dados_constituicao = ''
        	self.dados_destreza = ''
        	self.dados_inteligencia = ''
        	self.dados_sabedoria = ''
        	self.dados_carisma = ''
        	self.dados_forca_de_vontade = ''
        	self.dados_fe = ''
        	self.dados_sorte = ''
        	
        	self.forca_final = '0'
        	self.constituicao_final = '0'
        	self.destreza_final = '0'
        	self.inteligencia_final = '0'
        	self.sabedoria_final = '0'
        	self.carisma_final = '0'
        	self.forca_de_vontade_final = '0'
        	self.fe_final = '0'
        	self.sorte_final = '0'
        	
        	self.vida_inicial: int = 0
        	self.vida_por_nivel: int = 0
        	
        	self.mana_inicial: int = 0
        	self.mana_por_nivel: int = 0
        	
        	self.caminho: str = 'escolha um caminho'
        	
        	self.armas_personagem = {}
        	
        	self.magias_personagem = {}
        	
        	self.armaduras_personagem = {}
        	
        	self.itens_personagem = {}
        	
        	self.dedos_personagem = []
        	
        	self.aneis_equipados = []
        	
        	self.vida_extra = 0
        	
        	self.mana_extra = 0
        	
        	self.armadura_inicial = 0
        	
        	self.armadura_extra = 0
        	
        	self.forca_inicial = 0
        	
        	self.forca_extra = 0
        	
        	self.destreza_inicial = 0
        	
        	self.destreza_extra = 0
        	
        	self.constituicao_inicial = 0
        	
        	self.constituicao_extra = 0
        	
        	self.inteligencia_inicial = 0
        	
        	self.inteligencia_extra = 0
        	
        	self.sabedoria_inicial = 0
        	
        	self.sabedoria_extra = 0
        	
        	self.carisma_inicial = 0
        	
        	self.carisma_extra = 0
        	
        	self.forca_de_vontade_inicial = 0
        	
        	self.forca_de_vontade_extra = 0
        	
        	self.fe_inicial = 0
 
        	self.fe_extra = 0
        	
        	self.sorte_inicial = 0
        	
        	self.sorte_extra = 0
        	
        	#####
        	
        def abrir_aviso(self, texto):
        		self.popup_avisos.conteudo.text = texto
        		self.popup_avisos.open()
        	
        def abrir_tela_classe(self, instance):
        	self.popup_classe_personagem.open()
        	
        	self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_racial.text = self.forca_raca
        	self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_racial.text = self.destreza_raca
        	self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_racial.text = self.constituicao_raca
        	self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_racial.text = self.inteligencia_raca
        	self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_racial.text = self.sabedoria_raca
        	self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_racial.text = self.carisma_raca
        	self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_racial.text = self.forca_de_vontade_raca
        	self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_racial.text = self.fe_raca
        	self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_racial.text = self.sorte_raca
        	
        def abrir_tela_raca(self,  instance):
        	self.popup_raca_personagem.open()
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Seletor_raca.text = self.raca_raca
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca.text = self.forca_raca
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_destreza.text = self.destreza_raca
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_constituicao.text = self.constituicao_raca
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_inteligencia.text = self.inteligencia_raca
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sabedoria.text = self.sabedoria_raca
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_carisma.text = self.carisma_raca
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_forca_de_vontade.text = self.forca_de_vontade_raca
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_fe.text = self.fe_raca
        	self.popup_raca_personagem.Grid_raca.Scroll_raca.Grid_principal.Grid_atributos.Valor_sorte.text = self.sorte_raca
        	
        def abrir_popup_caminho(self, instance):
        	if self.Dados_pessoais.Botao_raca.text == 'raça do personagem' or self.Dados_pessoais.Botao_classe.text == 'classe do personagem' or self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_dados.text == '' or self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Constituicao_dados.text == '' or self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Destreza_dados.text == '' or self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Inteligencia_dados.text == '' or self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sabedoria_dados.text == '' or self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Carisma_dados.text == '' or self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Forca_de_vontade_dados.text == '' or self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Fe_dados.text == '' or self.popup_classe_personagem.Grid_principal.Scroll_classe.Grid_classe.Grid_atributos.Sorte_dados.text == '':
        		self.abrir_aviso('Escolha a raça, a classe e defina os atributos (na janela da classe) de seu personagem antes de escolher seu caminho')
        	else:
        		self.popup_caminho.open()
        	
        	
        
        def subir_nivel(self, instance):
        	if not self.Botao_caminho.text == 'Escolha seu caminho':
        		nivel = int(self.nivel.text)
        		nivel = nivel + 1
        		self.nivel.text = str(nivel)
        		if nivel > 1:
        			self.Botao_caminho.disabled = True
        	else:
        		self.abrir_aviso('Primeiro escolha seu caminho')
        	
        def descer_nivel(self, instance):
        	nivel = int(self.nivel.text)
        	if nivel > 1:
        		nivel = nivel - 1
        		self.nivel.text = str(nivel)
        		if nivel < 2:
        			self.Botao_caminho.disabled = False
        
        def atualizar_vida_e_mana(self, instance, value):
        	nivel = int(self.nivel.text)
        	self.Vida_maxima.text = str(self.vida_inicial + ((nivel - 1) * self.vida_por_nivel) + self.vida_extra)
        	self.Mana_maxima.text = str(self.mana_inicial + ((nivel - 1) * self.mana_por_nivel) + self.mana_extra)
        	
        def abrir_popup_alterar(self, instance, string_botao, string_grid, string_editar, string_qtd):
        	self.popup_alterar.item_que_vai_ser.text = getattr(self, string_botao, 0).text
        	self.popup_alterar.string_botao = string_botao
        	self.popup_alterar.string_grid = string_grid
        	self.popup_alterar.string_editar = string_editar
        	self.popup_alterar.string_qtd = string_qtd
        	botao_arma_ou_magia = getattr(self, string_botao)
        	texto_botao = botao_arma_ou_magia.text
        	if string_grid == "grid_magias":
        		if texto_botao in self.magias_personagem:
        			self.popup_alterar.item_que_vai_ser.text = self.magias_personagem[texto_botao]["nome"]
        			self.popup_alterar.descricao.text = self.magias_personagem[texto_botao]["descricao"]
        			self.popup_alterar.atributo_teste.text = self.magias_personagem[texto_botao]["teste"]
        			self.popup_alterar.dano.text = self.magias_personagem[texto_botao]["dano"]
        			self.popup_alterar.dano_minimo.text = self.magias_personagem[texto_botao]["dano minimo"]
        			self.popup_alterar.input_mana.text = self.magias_personagem[texto_botao]["mana"]
        		if not self.popup_alterar.label_mana.parent == self.popup_alterar.grid_info:
        			self.popup_alterar.grid_info.add_widget(self.popup_alterar.label_mana)
        		if not self.popup_alterar.input_mana.parent == self.popup_alterar.grid_info:
        			self.popup_alterar.grid_info.add_widget(self.popup_alterar.input_mana)
        		if self.popup_alterar.grid_info.opacity == 0:
        			self.popup_alterar.grid_info.opacity = 1
        		if self.popup_alterar.grid_info.disabled:
        			self.popup_alterar.grid_info.disabled = False
        	elif string_grid == "grid_armas":
        		if texto_botao in self.armas_personagem:
        			self.popup_alterar.item_que_vai_ser.text = self.armas_personagem[texto_botao]["nome"]
        			self.popup_alterar.descricao.text = self.armas_personagem[texto_botao]["descricao"]
        			self.popup_alterar.atributo_teste.text = self.armas_personagem[texto_botao]["teste"]
        			self.popup_alterar.dano.text = self.armas_personagem[texto_botao]["dano"]
        			self.popup_alterar.dano_minimo.text = self.armas_personagem[texto_botao]["dano minimo"]
        		if self.popup_alterar.label_mana.parent == self.popup_alterar.grid_info:
        			self.popup_alterar.grid_info.remove_widget(self.popup_alterar.label_mana)
        		if self.popup_alterar.input_mana.parent == self.popup_alterar.grid_info:
        			self.popup_alterar.grid_info.remove_widget(self.popup_alterar.input_mana)
        		if self.popup_alterar.grid_info.opacity == 0:
        			self.popup_alterar.grid_info.opacity = 1
        		if self.popup_alterar.grid_info.disabled:
        			self.popup_alterar.grid_info.disabled = False
        	elif instance in self.grid_itens.children:
        			if texto_botao in self.itens_personagem:
        				self.popup_alterar.descricao.text = self.itens_personagem[texto_botao]["descricao"]
        			self.popup_alterar.grid_info.opacity = 0
        			self.popup_alterar.grid_info.disabled = True
        			
        	self.popup_alterar.open()
        	
        def adicionar_arma_ou_magia(self, instance, arma_ou_magia):
        	grid_alvo = None
        	botao_alvo = None
        	
        	if arma_ou_magia == 'arma':
        		grid_alvo = self.grid_armas
        		botao_alvo = self.adicionar_arma
        	else:
        		grid_alvo = self.grid_magias
        		botao_alvo = self.adicionar_magia
        	
        	grid_alvo.remove_widget(botao_alvo)
        	
        	index = 1
        	
        	while hasattr(self, arma_ou_magia + '_' + str(index)):
        		index = index + 1
        		
        	setattr(self, arma_ou_magia + '_' + str(index), Button(
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	text = arma_ou_magia + ' ' + str(index),
        	on_release = self.abrir_mostrar_item))
        	
        	grid_alvo.add_widget(getattr(self, arma_ou_magia + '_' + str(index), 0))
        	
        	setattr(self, 'editar_' + arma_ou_magia + '_' + str(index), Button(
        	text = '...',
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = lambda instance: self.abrir_popup_alterar(instance, arma_ou_magia + '_' + str(index), 'grid_' + arma_ou_magia + 's', 'editar_' + arma_ou_magia + '_' + str(index), "")))
        	
        	grid_alvo.add_widget(getattr(self, 'editar_' + arma_ou_magia + '_' + str(index), 0))
        	
        	grid_alvo.add_widget(botao_alvo)
        
        def funcao_adicionar_armadura(self, instance):
        	self.grid_armadura.remove_widget(instance)
        	
        	index = 1
        	
        	while hasattr(self, "equipamento_" + str(index)):
        		index = index +1
        	
        	setattr(self, "equipamento_" + str(index), Button(
        	text = "armadura " + str(index),
        	size_hint_x = 1,
        	size_hint_y = None,
        	height = 75,
        	on_release = self.abrir_mostrar_item))
        	
        	self.grid_armadura.add_widget(getattr(self, "equipamento_" + str(index)))
        	
        	setattr(self, "ckbx_armadura_" + str(index), CheckBox(
        	size_hint = [None, None],
        	size = [75, 75],
        	on_release = self.contar_dedos_marcados))
        	
        	self.grid_armadura.add_widget(getattr(self, "ckbx_armadura_" + str(index)))
        	
        	setattr(self, "editar_armadura_" + str(index), Button(
        	size_hint = [None, None],
        	size = [75, 75],
        	text = "...",
        	on_release = lambda instance: self.abrir_editar_armadura(instance, "equipamento_" + str(index), "ckbx_armadura_" + str(index) , "editar_armadura_" + str(index))))
        	
        	self.grid_armadura.add_widget(getattr(self, "editar_armadura_" + str(index)))
        	
        	self.grid_armadura.add_widget(instance)
       
        def abrir_editar_armadura(self,  instance, botao_equipamento, ckbx_equipamento, editar_equipamento):
        	if eval("self." + botao_equipamento + ".text") in self.armaduras_personagem:
        		armadura_no_dicionario = self.armaduras_personagem[eval("self." + botao_equipamento + ".text")]
        		self.popup_alterar_armadura.item_que_vai_ser.text = armadura_no_dicionario["nome"]
        		self.popup_alterar_armadura.descricao.text = armadura_no_dicionario["descricao"]
        		self.popup_alterar_armadura.slot.text = armadura_no_dicionario["slot"]
        		self.popup_alterar_armadura.input_armadura.text = armadura_no_dicionario["armadura"]
        		self.popup_alterar_armadura.vida.text = armadura_no_dicionario["vida"]
        		self.popup_alterar_armadura.mana.text = armadura_no_dicionario["mana"]
        		self.popup_alterar_armadura.forca.text = armadura_no_dicionario["forca"]
        		self.popup_alterar_armadura.constituicao.text = armadura_no_dicionario["constituicao"]
        		self.popup_alterar_armadura.destreza.text = armadura_no_dicionario["destreza"]
        		self.popup_alterar_armadura.inteligencia.text = armadura_no_dicionario["inteligencia"]
        		self.popup_alterar_armadura.sabedoria.text = armadura_no_dicionario["sabedoria"]
        		self.popup_alterar_armadura.carisma.text = armadura_no_dicionario["carisma"]
        		self.popup_alterar_armadura.forca_de_vontade.text = armadura_no_dicionario["forca de vontade"]
        		self.popup_alterar_armadura.fe.text = armadura_no_dicionario["fe"]
        		self.popup_alterar_armadura.sorte.text = armadura_no_dicionario["sorte"]
        		self.popup_alterar_armadura.string_botao_equipamento = botao_equipamento
        		self.popup_alterar_armadura.string_ckbx_equipamento = ckbx_equipamento
        		self.popup_alterar_armadura.string_editar_equipamento = editar_equipamento
        		posicao = self.grid_armadura.children.index(instance)
        		self.popup_alterar_armadura.posicao_botao = posicao + 2
        		self.popup_alterar_armadura.open()
        		return 0
        	
        	self.popup_alterar_armadura.string_botao_equipamento = botao_equipamento
        	self.popup_alterar_armadura.string_ckbx_equipamento = ckbx_equipamento
        	self.popup_alterar_armadura.string_editar_equipamento = editar_equipamento
        	posicao = self.grid_armadura.children.index(instance)
        	texto_armadura = self.grid_armadura.children[posicao + 2].text
        	self.popup_alterar_armadura.item_que_vai_ser.text = texto_armadura
        	self.popup_alterar_armadura.posicao_botao = posicao + 2
        	self.popup_alterar_armadura.atualmente_selecionado = self.grid_armadura.children[posicao + 2].text
        	self.popup_alterar_armadura.open()
        	return 0
        	
        def abrir_mostrar_item(self, instance):
        	if instance.text not in self.armas_personagem and instance.text not in self.magias_personagem:
        		self.popup_mostrar_item.rolar_dano.opacity = 0
        		self.popup_mostrar_item.rolar_dano.disabled = True
        		self.popup_mostrar_item.rolar_teste.opacity = 0
        		self.popup_mostrar_item.rolar_teste.disabled = True
        	if instance.text in self.armas_personagem or instance.text in self.magias_personagem:
        		self.popup_mostrar_item.rolar_dano.opacity = 1
        		self.popup_mostrar_item.rolar_dano.disabled = False
        		self.popup_mostrar_item.rolar_teste.opacity = 1
        		self.popup_mostrar_item.rolar_teste.disabled = False
        	
        	if instance.text in self.armaduras_personagem:
        		self.popup_mostrar_item.title = instance.text
        		self.popup_mostrar_item.descrevimento.text = f"{self.armaduras_personagem[instance.text]['descricao']}\n Slot: {self.armaduras_personagem[instance.text]['slot']}\n Pontos de Armadura: {self.armaduras_personagem[instance.text]['armadura']}\n Dá {self.armaduras_personagem[instance.text]['vida']} pontos de vida,\n {self.armaduras_personagem[instance.text]['mana']} de mana,\n {self.armaduras_personagem[instance.text]['forca']} de força,\n {self.armaduras_personagem[instance.text]['constituicao']} de constituição,\n {self.armaduras_personagem[instance.text]['destreza']} de destreza,\n {self.armaduras_personagem[instance.text]['inteligencia']} de inteligência,\n {self.armaduras_personagem[instance.text]['sabedoria']} de sabedoria,\n {self.armaduras_personagem[instance.text]['carisma']} de carisma,\n {self.armaduras_personagem[instance.text]['forca de vontade']} de força de vontade,\n {self.armaduras_personagem[instance.text]['fe']} de fé,\n {self.armaduras_personagem[instance.text]['sorte']} de sorte"
        	elif instance.text in self.armas_personagem:
        		self.popup_mostrar_item.title = instance.text
        		self.popup_mostrar_item.descrevimento.text = f"{self.armas_personagem[instance.text]['descricao']}\n Teste: 1d100-{self.armas_personagem[instance.text]['teste']}\n Dano: {self.armas_personagem[instance.text]['dano']}\n Dano mínimo: {self.armas_personagem[instance.text]['dano minimo']}"
        	elif instance.text in self.itens_personagem:
        		self.popup_mostrar_item.title = instance.text
        		self.popup_mostrar_item.descrevimento.text = f"{self.itens_personagem[instance.text]['descricao']}"
        	elif instance.text in self.magias_personagem:
        		self.popup_mostrar_item.title = instance.text
        		self.popup_mostrar_item.descrevimento.text = f"{self.magias_personagem[instance.text]['descricao']}\n Teste: 1d100-{self.magias_personagem[instance.text]['teste']}\n Dano: {self.magias_personagem[instance.text]['dano']}\n Dano mínimo: {self.magias_personagem[instance.text]['dano minimo']}\n Custo de mana:{self.magias_personagem[instance.text]['mana']}"
        	else:
        		self.popup_mostrar_item.title = "Mostrar item"
        		self.popup_mostrar_item.descrevimento.text = 'Clique em um item com informações'
        	
        	self.popup_mostrar_item.open()
        	
        def contar_dedos_marcados(self, instance):
        	time.sleep(0.15)
        	marcados = 0
        	for ckbx in self.grid_armadura.children:
        		if isinstance(ckbx, CheckBox):
        			if hasattr(ckbx, "grupo_customizado"):
        				if ckbx.grupo_customizado == "Dedo":
        					if ckbx.state == "down":
        						marcados = marcados + 1				
        	if marcados > 8:
        					instance.state = "normal"
        					self.abrir_aviso("Você já tem 8 de 8 anéis equipados! Desequipe algum antes de equipar este!")
        	
        	self.aplicar_atributos_do_equipamento(instance)
        					
        	
        def aplicar_atributos_do_equipamento(self, instance):
        	equipados = []
        	time.sleep(0.2)
        	for ckbx in self.grid_armadura.children:
        			if isinstance(ckbx, CheckBox):
        				if ckbx.state == "down":
        					index = self.grid_armadura.children.index(ckbx) +1
        					texto_botao = self.grid_armadura.children[index].text
        					if texto_botao in self.armaduras_personagem:
        						equipados.append(self.armaduras_personagem[texto_botao])
        						
        	mapeamento = {
        	"vida": "vida_extra",
        	"mana": "mana_extra",
        	"armadura": "armadura_extra",
        	"forca": "forca_extra",
        	"destreza": "destreza_extra",
        	"constituicao": "constituicao_extra",
        	"inteligencia": "inteligencia_extra",
        	"sabedoria": "sabedoria_extra",
        	"carisma": "carisma_extra",
        	"forca de vontade": "forca_de_vontade_extra",
        	"fe": "fe_extra",
        	"sorte": "sorte_extra"}
        	
        	for attr in mapeamento.values():
        			setattr(self, attr, 0)
        			
        	for equipamento in equipados:
        		  	for chave, atributo_final in mapeamento.items():
        		  		valor_item = int(equipamento.get(chave, 0))
        		  		valor_atual = getattr(self, atributo_final)
        		  		setattr(self, atributo_final, valor_atual + valor_item)
        	   	
        	self.atualizar_vida_e_mana(self.nivel, 0)
        	
        	self.Valor_forca.text = str(int(self.forca_inicial) + self.forca_extra)
        	self.Valor_constituicao.text = str(int(self.constituicao_inicial) + self.constituicao_extra)
        	self.Valor_destreza.text = str(int(self.destreza_final) + self.destreza_extra)
        	self.Valor_inteligencia.text = str(int(self.inteligencia_inicial) + self.inteligencia_extra)
        	self.Valor_sabedoria.text = str(int(self.sabedoria_inicial) + self.sabedoria_extra)
        	self.Valor_carisma.text = str(int(self.carisma_inicial) + self.carisma_extra)
        	self.Valor_forca_de_vontade.text = str(int(self.forca_de_vontade_inicial) + self.forca_de_vontade_extra)
        	self.Valor_fe.text = str(int(self.fe_inicial) + self.fe_extra)
        	self.Valor_sorte.text = str(int(self.sorte_inicial) + self.sorte_extra)
        	
        def atualizar_altura_grid(self, instance, value):
        	if instance.parent in self.grid_seguinte.children:
        		instance.height = (math.ceil(len(instance.children) / 2) * 75) + 25
        		self.grid_seguinte.height = max(self.grid_armas.height, self.grid_magias.height)
        	elif instance == self.grid_armadura or instance == self.grid_itens:
        		instance.height = (math.ceil(len(instance.children) / 3) * 75) + 25
        
        def abrir_rolar(self, instance, formula):
        	self.popup_rolar.formula = formula
        	
        	self.popup_rolar.prestes_a_rolar.text = f'Você está prestes a rolar {formula}.\nQuer adicionar modificadores?'
        	
        	self.popup_rolar.resultado.text = f'Formula resultante:\n{formula}'
        	
        	self.popup_rolar.open()
        
        def testar_webhook(self, instance):
        	webhook_url = "https://discord.com/api/webhooks/1496642360417980519/QOSdpuItyuat8jtDlYjU5KhyYx4BkCO2iSXkWNG-nVYc8XaJiVkyJuoLEH50OqwivZEx"
        	
        	data = {
        	"content": "1d100",
        	"username": "Ficha RPG Eras"}
        	
        	response = requests.post(webhook_url, json=data)
        
        def adicionar_item(self, instance):
		      	index = 1
		      	while hasattr(self, "item_" + str(index)):
		      		index += 1
		      	self.grid_itens.remove_widget(instance)
		      	setattr(self, "item_" +  str(index), Button(
		      	text = "item " + str(index),
		      	size_hint_y = None,
		      	height = 75))
		      	
		      	self.grid_itens.add_widget(getattr(self, "item_" +  str(index)))
		      	
		      	setattr(self, "quantidade_" + str(index), TextInput(
		      	multiline = False,
		      	size_hint = [None, None],
		      	size = [100, 75],
		      	))
		      	
		      	self.grid_itens.add_widget(getattr(self, "quantidade_" + str(index)))
		      	
		      	setattr(self, "editar_item_" + str(index), Button(
		      	text = "...",
		      	size_hint = [None, None],
		      	size = [75, 75],
		      	on_release = lambda instance: self.abrir_popup_alterar(instance, "item_" + str(index), "grid_itens", "editar_item_" + str(index), "quantidade_" + str(index))))
		      	
		      	self.grid_itens.add_widget(getattr(self, "editar_item_" + str(index)))
		      	
		      	self.grid_itens.add_widget(instance)
		      	

		      				
												
class MinhaApp(App):
    def build(self):
    	return RootWidget()

    	
    	
    	
    
    	
if __name__ == '__main__':
    MinhaApp().run()
    