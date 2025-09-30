from classes import *
import time
processador = Processador("Ryzen 7 5700X", "3.4")
memoriaRam = MemoriaRAM("16", "Kingston")
armazenamento = Armazenamento("HD", "1000")

computador = Computador("Dell", "Inspiron 15", processador, memoriaRam, armazenamento)
print(computador.ligar())


time.sleep(2)
print("VOU EXCLUIR AGORA O COMPUTADOR")
time.sleep(1)
del computador

# tentar acessar depois (vai dar erro, porque n existe mais)
time.sleep(1)
try:
    print(computador.ligar())
except NameError as erro:
    print(f"Erro: {erro}")

#vamos tentar acessar uma classe que compoe o computador
try:
    print(processador.getModelo())
except NameError as erro:
    print(f"Nao da para acessar - {erro}")
