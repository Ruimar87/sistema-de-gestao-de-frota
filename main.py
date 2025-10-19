from veiculos.carro_passeio import CarroPasseio
from veiculos.caminhao_carga import CaminhaoCarga

def main():
    print("=== Sistema de Gestão de Frota ===")
    print()

    carro = CarroPasseio("Toyota", "Corolla", 2020, "ABC12345XYZ", "Prata", 35000, 4, "Gasolina")
    carro.exibir_informacoes(True)
    carro.registrar_manutencao("Troca de óleo", 350.00)
    carro.calcular_depreciacao(3, 0.05)

    print("\n---\n")

    caminhao = CaminhaoCarga("Volvo", "FH16", 2018, "DEF67890XYZ", "Branco", 120000, 25.0, 6)
    caminhao.exibir_informacoes(True)
    caminhao.registrar_vistoria("Vistoria anual", 0)

if __name__ == "__main__":
    main()
