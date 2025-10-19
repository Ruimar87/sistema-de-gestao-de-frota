#  Sistema de Gestão de Frota 

## Descrição do Projeto
Este projeto consiste em um **Sistema de Gestão de Frota** desenvolvido em **Python**, aplicando conceitos de **Programação Orientada a Objetos (POO)**, como **Herança**, **Polimorfismo** e **Encapsulamento**. O sistema permite gerenciar diferentes tipos de veículos, registrar manutenções e vistorias, além de calcular depreciação de carros de passeio.

O objetivo é fornecer uma base funcional e extensível para controle de frotas de veículos, podendo ser expandido para incluir funcionalidades como relatórios, alertas de manutenção e integração com bancos de dados.

---

## Estrutura do Código

### 1. Classe Base: `Veiculo`
A classe **Veiculo** é a superclasse que contém atributos e métodos comuns a todos os veículos.

**Atributos principais:**
- `_marca`
- `_modelo`
- `_ano_fabricacao`
- `_chassi`
- `_cor`
- `_quilometragem`

**Métodos:**
- `registrar_manutencao(tipo, custo)`: Registra manutenções realizadas no veículo.
- `exibir_informacoes(detalhado=False)`: Exibe informações básicas ou detalhadas do veículo.  

---

### 2. Subclasse: `CarroPasseio`
Especialização da classe `Veiculo` para carros de passeio.

**Atributos adicionais:**
- `_numero_portas`
- `_tipo_combustivel`

**Métodos:**
- `calcular_depreciacao(anos_uso, taxa_extra)`: Calcula a depreciação estimada do carro.
- `exibir_informacoes(detalhado=False)`: Sobrescreve o método da classe base para incluir informações específicas.

---

### 3. Subclasse: `CaminhaoCarga`
Especialização da classe `Veiculo` para caminhões de carga.

**Atributos adicionais:**
- `_capacidade_toneladas`
- `_eixos`

**Métodos:**
- `registrar_vistoria(motivo, multa=0)`: Registra vistorias do caminhão, com ou sem multa.
- `exibir_informacoes(detalhado=False)`: Sobrescreve o método da classe base para incluir informações específicas.

---

## Conceitos de POO Aplicados
- **Herança:** `CarroPasseio` e `CaminhaoCarga` herdam atributos e métodos da classe `Veiculo`.
- **Polimorfismo:** Método `exibir_informacoes` é sobrescrito nas subclasses para exibir informações específicas.
- **Encapsulamento:** Atributos privados (prefixados com `_`) são protegidos, sendo acessíveis apenas por métodos da classe.

---

## Como Executar

PELO TERMINAL DO VS CODE.
Abra o terminal: Terminal → New Terminal.
Navegue até a pasta do arquivo (se necessário):
cd caminho/para/GestaoFrota
python gestao_frota.py

PELO BOTÃO “Run” DO VS CODE
Com o arquivo gestao_frota.py aberto, clique no botão Run (ícone de “play”) no canto superior direito.
O terminal integrado exibirá o resultado

**ALUNO: RUIMAR CLETO DE ALBUQUERQUE SILVANO**