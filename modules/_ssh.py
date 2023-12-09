class shell:
    def __init__(self,parameters) -> None:
        
        self.device_args = {
            "device_type": "huawei_smartax",
            "host": parameters["host"],
		    "username": parameters["user"],
            "password": parameters["passw"]
        }

        self.connect()
    
    def connect(self):
        from netmiko import ConnectHandler

        print(f"Conectando ao host: {self.device_args['host']}...")

        try:
            self.ssh_connection = ConnectHandler(**self.device_args)
    
            return self.ssh_connection


        except Exception as e:
            print(f"Erro ao conectar ao SSH {e}")

    def exec(self,command):
        self.ssh_connection.enable()
        self.ssh_connection.config_mode()
        res = self.ssh_connection.send_command(command)
        print(res)

    def disconnect(self):
        self.ssh_connection.disconnect()