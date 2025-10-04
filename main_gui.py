import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import time
from datetime import datetime
import schedule
from scraper import ScraperPassagens
from notifier import Notificador
from config import *


class MonitorPassagensGui:
    def __init__(self, root):
        self.root = root
        self.root.title("Monitor de passagem Aéreas ✈️")
        self.root.geometry("800x700")
        self.root.configure(bg='#f0f0f0')

        self.scraper = ScraperPassagens()
        self.notificador = Notificador()
        self.monirando = False
        self.melhor_preco = float ('inf')

        self.setup_ui()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row= 0, column=0 , sticky=(tk.W, tk.E, tk.N, tk.S))


        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0,weight=1)
        main_frame.columnconfigure(1, weight=1)


        #titulo

        title_label = ttk.Label(
            text="✈️ Monitor de Passagens Aéreas", 
            font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))


# frame de configuração
        config_frame = ttk.Label(main_frame, text=("Configurações da busca"))
        config_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        config_frame.columnconfigure(1, weight=1)

#origem
    ttk.Label(config_frame, text="Destino (Código):").grip(row=1, column=0, sticky=tk.W, pady=2)
    self.origem_var= tk.StringVar(value=ORIGEM)
    ttk.Entry(config_frame, textvariable=self.origem_var, width=10).grid(row=1, column=0, sticky=tk.W, pady=2)

    # destino
    ttk.Label(cofing_frame, text="Origem(Codigo):").grid(row=0, column=0,sticky=tk.W, pady=2)
    self.destino_var = tk.StringVar(value=DESTINO)
    ttk.Entry(config_frame, textvariable=self.destino_var, width=10).grid(row=1, column=1, sticky=tk.W, pady=2)
