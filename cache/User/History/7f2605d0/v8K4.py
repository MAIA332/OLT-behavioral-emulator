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

        with open("system/sessions.json") as file:
            self.sessions = json.load(file)

        self.osParams ={
            "SO":platform.system()
        }

        self.login()

    def login(self):
        user = input("~User: ")
        passw = input("~Passw: ")

        for i in self.users:
            if i["user"] == user and i["pass"]==passw:

                new_session ={user:True}
                self.sessions.append(new_session)

                with open("system/sessions.json") as file:
                    json.dump(self.sessions,file)

                print("Usuário auenticado")


    def console(self):
        while True:
            cd = input("~root@olt")