class Veiculo:
    def __init__(self, modelo, placa, valor_diaria):
        self.set_modelo(modelo)
        self.set_placa(placa)
        self.set_valor_diaria(valor_diaria)

    # Getter e Setter do modelo
    def get_modelo(self):
        return self.__modelo

    def set_modelo(self, modelo):
        if not isinstance(modelo, str) or not modelo.strip():
            raise ValueError("O modelo deve ser um texto válido.")
        self.__modelo = modelo.strip()

    # Getter e Setter da placa
    def get_placa(self):
        return self.__placa

    def set_placa(self, placa):
        if not isinstance(placa, str) or not placa.strip():
            raise ValueError("A placa deve ser um texto válido.")
        self.__placa = placa.strip().upper()

    # Getter e Setter do valor da diária
    def get_valor_diaria(self):
        return self.__valor_diaria

    def set_valor_diaria(self, valor_diaria):
        if valor_diaria <= 0:
            raise ValueError("O valor da diária deve ser maior que zero.")
        self.__valor_diaria = valor_diaria

    # Método que será sobrescrito pelas subclasses
    def calcular_aluguel(self, dias):
        if dias <= 0:
            raise ValueError("A quantidade de dias deve ser maior que zero.")

        return self.__valor_diaria * dias


class Carro(Veiculo):
    def __init__(self, modelo, placa, valor_diaria, portas):
        super().__init__(modelo, placa, valor_diaria)

        if portas <= 0:
            raise ValueError("A quantidade de portas deve ser maior que zero.")

        self.__portas = portas

    def get_portas(self):
        return self.__portas

    def set_portas(self, portas):
        if portas <= 0:
            raise ValueError("A quantidade de portas deve ser maior que zero.")
        self.__portas = portas

    # Polimorfismo: sobrescreve calcular_aluguel
    def calcular_aluguel(self, dias):
        if dias <= 0:
            raise ValueError("A quantidade de dias deve ser maior que zero.")

        valor_base = self.get_valor_diaria() * dias
        taxa_limpeza = 50.00

        return valor_base + taxa_limpeza


class Moto(Veiculo):
    def __init__(self, modelo, placa, valor_diaria, cilindradas):
        super().__init__(modelo, placa, valor_diaria)

        if cilindradas <= 0:
            raise ValueError("A quantidade de cilindradas deve ser maior que zero.")

        self.__cilindradas = cilindradas

    def get_cilindradas(self):
        return self.__cilindradas

    def set_cilindradas(self, cilindradas):
        if cilindradas <= 0:
            raise ValueError("A quantidade de cilindradas deve ser maior que zero.")
        self.__cilindradas = cilindradas

    # Polimorfismo: sobrescreve calcular_aluguel
    def calcular_aluguel(self, dias):
        if dias <= 0:
            raise ValueError("A quantidade de dias deve ser maior que zero.")

        valor_base = self.get_valor_diaria() * dias
        desconto = valor_base * 0.10

        return valor_base - desconto


# ==========================================================
# SISTEMA DE GESTÃO DE FROTA
# ==========================================================

# Lista centralizada com objetos heterogêneos
frota = []


def cadastrar_carro():
    try:
        print("\n--- CADASTRO DE CARRO ---")

        modelo = input("Digite o modelo: ")
        placa = input("Digite a placa: ")

        valor_diaria = float(
            input("Digite o valor da diária: R$ ")
        )

        portas = int(
            input("Digite a quantidade de portas: ")
        )

        carro = Carro(
            modelo,
            placa,
            valor_diaria,
            portas
        )

    except ValueError as erro:
        print(f"\nErro: {erro}")

    else:
        frota.append(carro)
        print("\nCarro cadastrado com sucesso!")

    finally:
        print("Operação de cadastro finalizada.")


def cadastrar_moto():
    try:
        print("\n--- CADASTRO DE MOTO ---")

        modelo = input("Digite o modelo: ")
        placa = input("Digite a placa: ")

        valor_diaria = float(
            input("Digite o valor da diária: R$ ")
        )

        cilindradas = int(
            input("Digite a quantidade de cilindradas: ")
        )

        moto = Moto(
            modelo,
            placa,
            valor_diaria,
            cilindradas
        )

    except ValueError as erro:
        print(f"\nErro: {erro}")

    else:
        frota.append(moto)
        print("\nMoto cadastrada com sucesso!")

    finally:
        print("Operação de cadastro finalizada.")


def listar_veiculos():
    print("\n--- VEÍCULOS CADASTRADOS ---")

    if not frota:
        print("Nenhum veículo cadastrado.")
        return

    for indice, veiculo in enumerate(frota, start=1):
        print(f"\nVeículo {indice}")
        print(f"Tipo: {type(veiculo).__name__}")
        print(f"Modelo: {veiculo.get_modelo()}")
        print(f"Placa: {veiculo.get_placa()}")
        print(f"Valor da diária: R$ {veiculo.get_valor_diaria():.2f}")

        if isinstance(veiculo, Carro):
            print(f"Portas: {veiculo.get_portas()}")

        elif isinstance(veiculo, Moto):
            print(f"Cilindradas: {veiculo.get_cilindradas()}")


def calcular_alugueis():
    if not frota:
        print("\nNenhum veículo cadastrado.")
        return

    try:
        dias = int(
            input("\nDigite a quantidade de dias de aluguel: ")
        )

        if dias <= 0:
            raise ValueError(
                "A quantidade de dias deve ser maior que zero."
            )

    except ValueError as erro:
        print(f"\nErro: {erro}")

    else:
        print("\n--- VALORES DOS ALUGUÉIS ---")

        total = 0

        # POLIMORFISMO
        # A mesma chamada calcular_aluguel()
        # produz resultados diferentes dependendo
        # do tipo do objeto.
        for veiculo in frota:
            valor = veiculo.calcular_aluguel(dias)

            print(
                f"{veiculo.get_modelo()} "
                f"({type(veiculo).__name__}) "
                f"- R$ {valor:.2f}"
            )

            total += valor

        print("-" * 40)
        print(f"Total dos aluguéis: R$ {total:.2f}")

    finally:
        print("Operação de cálculo finalizada.")


def buscar_veiculo():
    try:
        placa = input(
            "\nDigite a placa do veículo que deseja buscar: "
        ).strip().upper()

        if not placa:
            raise ValueError("A placa não pode ficar vazia.")

        encontrado = None

        for veiculo in frota:
            if veiculo.get_placa() == placa:
                encontrado = veiculo
                break

        if encontrado is None:
            raise LookupError(
                "Nenhum veículo encontrado com essa placa."
            )

    except ValueError as erro:
        print(f"\nErro: {erro}")

    except LookupError as erro:
        print(f"\nBusca: {erro}")

    else:
        print("\n--- VEÍCULO ENCONTRADO ---")
        print(f"Tipo: {type(encontrado).__name__}")
        print(f"Modelo: {encontrado.get_modelo()}")
        print(f"Placa: {encontrado.get_placa()}")
        print(
            f"Valor da diária: "
            f"R$ {encontrado.get_valor_diaria():.2f}"
        )

    finally:
        print("Operação de busca finalizada.")


def menu():
    while True:
        print("\n")
        print("=" * 45)
        print("     SISTEMA DE GESTÃO DE FROTA")
        print("=" * 45)
        print("1 - Cadastrar carro")
        print("2 - Cadastrar moto")
        print("3 - Listar veículos")
        print("4 - Calcular aluguéis")
        print("5 - Buscar veículo por placa")
        print("0 - Sair")
        print("=" * 45)

        try:
            opcao = int(input("Escolha uma opção: "))

        except ValueError:
            print("\nErro: digite apenas números para escolher uma opção.")
            continue

        try:
            if opcao == 1:
                cadastrar_carro()

            elif opcao == 2:
                cadastrar_moto()

            elif opcao == 3:
                listar_veiculos()

            elif opcao == 4:
                calcular_alugueis()

            elif opcao == 5:
                buscar_veiculo()

            elif opcao == 0:
                print("\nSistema encerrado. Até mais!")
                break

            else:
                raise ValueError(
                    "Opção inexistente. Escolha uma opção do menu."
                )

        except ValueError as erro:
            print(f"\nErro: {erro}")


# ==========================================================
# INÍCIO DO PROGRAMA
# ==========================================================

if __name__ == "__main__":
    menu()
