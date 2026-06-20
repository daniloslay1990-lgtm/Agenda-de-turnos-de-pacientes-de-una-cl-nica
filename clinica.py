# Estructura para los datos de la cita
class DatosCita:
    def __init__(self, especialidad, doctor):
        self.especialidad = especialidad
        self.doctor = doctor


# Clase Paciente
class Paciente:
    def __init__(self, cedula, nombre, edad, especialidad, doctor, fila, columna):
        self.cedula = cedula
        self.nombre = nombre
        self.edad = edad
        self.cita = DatosCita(especialidad, doctor)
        self.fila = fila
        self.columna = columna


# Clase principal
class GestionTurnos:

    def __init__(self):
        self.lista_pacientes = []
        self.matriz_horarios = [
            ["Disponible", "Disponible", "Disponible"],
            ["Disponible", "Disponible", "Disponible"],
            ["Disponible", "Disponible", "Disponible"]
        ]

    def registrar_turno(self):

        print("\n--- REGISTRO DE NUEVO TURNO ---")

        cedula = input("Ingrese Cedula/ID: ")
        nombre = input("Ingrese Nombre Completo: ")
        edad = int(input("Ingrese Edad: "))
        especialidad = input("Especialidad: ")
        doctor = input("Nombre del Medico: ")

        dia = int(input("Seleccione Dia (0:Lunes, 1:Miercoles, 2:Viernes): "))
        hora = int(input("Seleccione Horario (0:08:00, 1:10:00, 2:14:00): "))

        if 0 <= dia < 3 and 0 <= hora < 3:

            if self.matriz_horarios[dia][hora] == "Disponible":

                paciente = Paciente(
                    cedula,
                    nombre,
                    edad,
                    especialidad,
                    doctor,
                    dia,
                    hora
                )

                self.lista_pacientes.append(paciente)

                self.matriz_horarios[dia][hora] = f"Ocupado - {cedula}"

                print("\n>> Turno registrado correctamente.")

            else:
                print("\nError: Horario ocupado.")

        else:
            print("\nError: Datos fuera de rango.")

    def listar_pacientes(self):

        print("\n===== LISTADO DE PACIENTES =====")

        for p in self.lista_pacientes:

            print("------------------------------")
            print("Cedula:", p.cedula)
            print("Nombre:", p.nombre)
            print("Edad:", p.edad)
            print("Especialidad:", p.cita.especialidad)
            print("Doctor:", p.cita.doctor)

    def buscar_por_cedula(self):

        busqueda = input("\nIngrese la Cedula: ")

        encontrado = False

        for p in self.lista_pacientes:

            if p.cedula == busqueda:

                print("\n--- INFORMACION DE LA CITA ---")
                print("Nombre:", p.nombre)
                print("Edad:", p.edad)
                print("Especialidad:", p.cita.especialidad)
                print("Doctor:", p.cita.doctor)
                print("Fila:", p.fila)
                print("Columna:", p.columna)

                encontrado = True
                break

        if not encontrado:
            print("Paciente no encontrado.")

    def mostrar_matriz(self):

        dias = ["Lunes", "Miercoles", "Viernes"]

        print("\n--- MATRIZ DE HORARIOS ---")

        for i in range(3):

            print(dias[i], end=" -> ")

            for j in range(3):

                print(self.matriz_horarios[i][j], end=" | ")

            print()


# Programa principal

sistema = GestionTurnos()

while True:

    print("\n==============================")
    print("CONTROL DE TURNOS MEDICOS")
    print("==============================")

    print("1. Registrar turno")
    print("2. Listar pacientes")
    print("3. Buscar por cedula")
    print("4. Mostrar matriz")
    print("5. Salir")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        sistema.registrar_turno()

    elif opcion == 2:
        sistema.listar_pacientes()

    elif opcion == 3:
        sistema.buscar_por_cedula()

    elif opcion == 4:
        sistema.mostrar_matriz()

    elif opcion == 5:
        print("Cerrando sistema...")
        break

    else:
        print("Opcion invalida.")