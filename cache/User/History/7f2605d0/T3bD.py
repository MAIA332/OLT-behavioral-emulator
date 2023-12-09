import sys
import os
import platform
import subprocess
import json
import datetime
from colorama import Fore, Back, Style, init

class Terminal:
    def __init__(self) -> None:

        # Inicializar o colorama (precisa ser chamado no início do programa)
        init(autoreset=True)

        # Inicialização dos parametros de configuração
        with open("configs/commands.json") as file:
            self.commands = json.load(file)

        with open("configs/users.json") as file:
            self.users = json.load(file)

        with open("configs/hosts.json") as file:
            self.hosts = json.load(file)

        self.osParams ={
            "SO":platform.system()
        }

    def console(self):
        while True:
            cd = input("~root@olt")

