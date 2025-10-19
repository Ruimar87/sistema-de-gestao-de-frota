from veiculos.veiculo import Veiculo

class CaminhaoCarga(Veiculo):
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem, capacidade_toneladas, eixos):
        super().__init__(marca, modelo, ano_fabricacao, chassi, cor, quilometragem)
        self._capacidade_toneladas = capacidade_toneladas
        self._eixos = eixos

    def registrar_vistoria(self, motivo, multa=0):
        if multa > 0:
            print(f"🚨 Vistoria registrada: {motivo} - Multa: R$ {multa:.2f}")
        else:
            print(f"🧾 Vistoria registrada: {motivo} - Sem multa.")

    def exibir_informacoes(self, detalhado=False):
        super().exibir_informacoes(detalhado)
        if detalhado:
            print(f"Capacidade de Carga: {self._capacidade_toneladas} toneladas")
            print(f"Número de Eixos: {self._eixos}")
