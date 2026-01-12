class Carro:
    carros = []
    
    def __init__(self, modelo = '', cor = '', ano = int):
        self.modelo = modelo
        self.cor = cor
        self.ano = ano
        Carro.carros.append(self)

    def __str__(self):
        return f'{self.modelo}, | {self.cor}, | {self.ano}'
    
    def listar_carros():
        for carro in Carro.carros:
            print(f'{carro.modelo}, | {carro.cor}, | {carro.ano}')
        



carro1 = Carro(modelo = 'Volkswagen Gol 1.6', cor = 'Branco', ano = 2015)
carro2 = Carro(modelo = 'Fiat Uno Vivace', cor = 'Prata', ano = 2012)
carro3 = Carro(modelo = 'Chevrolet Onix Plus', cor = 'Vermelho', ano = 2023)
carro4 = Carro(modelo = 'Hyundai HB20 Sense', cor = 'Preto', ano = 2021)
carro5 = Carro(modelo = 'Ford Ka SE', cor = 'Azul', ano = 2019)

Carro.listar_carros()

