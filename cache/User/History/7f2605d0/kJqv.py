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
            self.commands_desc = json.load(file)

        with open("configs/users.json") as file:
            self.users = json.load(file)

        with open("configs/hosts.json") as file:
            self.hosts = json.load(file)

        with open("system/sessions.json") as file:
            self.sessions = json.load(file)

        self.osParams ={
            "SO":platform.system()
        }

        self.commands ={
            "logout":self.logout
        }

        if self.login() == True:
            self.console()

    def login(self):

        def autentique():
            self.sessions[self.user] = True

            with open("system/sessions.json","w") as file:
                json.dump(self.sessions,file)

            print("Usuário auenticado")
            return True
        
        self.user = input("~User: ")
        self.passw = input("~Passw: ")

        for i in self.users:
            if i["user"] == self.user and i["pass"]==self.passw:

                try:
                    if self.sessions[self.user] == True:
                        print("Usuário já logado")
                        return True
                    
                    elif self.sessions[self.user] == False:
                        autentique()
                except:
                    autentique()
                
        print("usuário não existente")
        return False

    def logout(self):
        try:
            self.sessions[self.user] == False
            with open("system/sessions.json","w") as file:
                json.dump(self.sessions,file)

            print("Usuário desautenticado")
            
        except Exception as e:
            print(f"Error {e}\n")

    def console(self):
        while True:
            cd = input(f"~{self.user}@olt: ")
            
            try:
                self.commands[cd]()

            except Exception as e:
                print(f"Error {e}\n")