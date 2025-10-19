class Veiculo:
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem):
        self._marca = marca
        self._modelo = modelo
        self._ano_fabricacao = ano_fabricacao
        self._chassi = chassi
        self._cor = cor
        self._quilometragem = quilometragem

    def registrar_manutencao(self, tipo, custo):
        print(f"✅ Manutenção registrada: {tipo} - Custo: R$ {custo:.2f}")

    def exibir_informacoes(self, detalhado=False):
        if detalhado:
            print("📋 Informações completas:")
            print(f"Marca: {self._marca}")
            print(f"Modelo: {self._modelo}")
            print(f"Ano: {self._ano_fabricacao}")
            print(f"Chassi: {self._chassi}")
            print(f"Cor: {self._cor}")
            print(f"Quilometragem: {self._quilometragem} km")
        else:
            print(f"{self._marca} {self._modelo} - {self._quilometragem} km")
