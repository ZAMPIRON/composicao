class Processador:
    def __init__(self, modelo, velocidade_ghz):
        self.__modelo = modelo
        self.__velocidade_ghz = velocidade_ghz
    def getModelo(self):
        return self.__modelo
    def getVelocidade_ghz(self):
        return self.__velocidade_ghz
    def __str__(self):
        return f"{self.modelo} - {self.velocidade_ghz} GHz"

class MemoriaRAM:
    def __init__(self, capacidade_gb, tipo):
        self.__capacidade_gb = capacidade_gb
        self.__tipo = tipo
    def getCapacidade_gb(self):
        return self.__capacidade_gb
    def getTipo(self):
        return self.__tipo
    def __str__(self):
        return f"{self.capacidade_gb} GB - {self.tipo}"

class Armazenamento:
    def __init__(self, tipo_ssdhd, capacidade_gb):
        self.__tipo_ssdhd = tipo_ssdhd
        self.__capacidade_gb = capacidade_gb
    def getTipo_ssdh(self):
        return self.__tipo_ssdhd
    def getCapacidade_gb(self):
        return self.__capacidade_gb
    def __str__(self):
        return f"{self.tipo} - {self.capacidade_gb} GB"
    
class Computador:
    def __init__(self, marca, modelo, processador, memoriaRam, armazenamento):
        self.__marca = marca
        self.__modelo = modelo
        self.__processador = processador
        self.__memoriaRAM = memoriaRam
        self.__armazenamento = armazenamento
    def getMarca(self):
        return self.__marca
    def getModelo(self):
        return self.__modelo
    def getProcessador(self):
        return self.__processador
    def getMemoriaRAM(self):
        return self.__memoriaRAM
    def getArmazenamento(self):
        return self.__armazenamento
    

    def ligar(self):
        return (
            f"O computador está ligando...\n"
            f"MARCA - {self.getMarca()}\n"
            f"MODELO - {self.getModelo()}\n"
            f"PROCESSADOR - {self.__processador.getModelo()} - {self.__processador.getVelocidade_ghz()} GHz\n"
            f"MEMÓRIA RAM - {self.__memoriaRAM.getCapacidade_gb()} GB - {self.__memoriaRAM.getTipo()}\n"
            f"ARMAZENAMENTO - {self.__armazenamento.getTipo_ssdh()} - {self.__armazenamento.getCapacidade_gb()} GB"
        )
    