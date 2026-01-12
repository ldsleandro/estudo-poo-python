class Restaurante:
    def __init__(self, nome, categoria, capacidade, nota_avaliacao, ativo=False):
        self.nome = nome
        self.categoria = categoria
        self.capacidade = capacidade
        self.nota_avaliacao = nota_avaliacao
        self.ativo = ativo


restaurante_sushi = Restaurante(
    nome='Sushi Legal',
    categoria='Japonês',
    capacidade=100,
    nota_avaliacao=4.9,
    ativo=False
)