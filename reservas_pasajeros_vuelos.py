import os
import pickle
from datetime import datetime
import re

#PROVINCIAS en una lista, guardada en una constante
PROVINCIAS = [
    "Buenos Aires",
    "Catamarca",
    "Chaco",
    "Chubut",
    "Córdoba",
    "Corrientes",
    "Entre Ríos",
    "Formosa",
    "Jujuy",
    "La Pampa",
    "La Rioja",
    "Mendoza",
    "Misiones",
    "Neuquén",
    "Río Negro",
    "Salta",
    "San Juan",
    "San Luis",
    "Santa Cruz",
    "Santa Fe",
    "Santiago del Estero",
    "Tierra del Fuego",
    "Tucumán"
]

#quita las tildes de la palabra ingresada (provincias)
def quitar_tildes(palabra: str):
    nueva_palabra = ""
    for v in palabra:
        if v not in ["á", "é", "í", "ó", "ú", "Á", "É", "Í", "Ó", "Ú"]:
            nueva_palabra = nueva_palabra + v
        else:
            if v in ('á', 'Á'):
                nueva_palabra = nueva_palabra + 'a'
            elif v in ('é', 'É'):
                nueva_palabra = nueva_palabra + 'e'
            elif v in ('í', 'Í'):
                nueva_palabra = nueva_palabra + 'i'
            elif v in ('ó', 'Ó'):
                nueva_palabra = nueva_palabra + 'o'
            elif v in ('ú', 'Ú'):
                nueva_palabra = nueva_palabra + 'u'
    return nueva_palabra

#compara origen/destino ingresado con PROVINCIAS: list[]
def prov_valida(prov: str):
    if not prov or not isinstance(prov, str): #
        return False
    prov_norm = quitar_tildes(prov.strip().lower())
    for p in PROVINCIAS:
        if prov_norm == quitar_tildes(p.lower()):
            return True
    return False


# --- FEACHA Y HORA ---
class FechaHora:
    def __init__(self, fecha_hora_str: str = None):
        if not fecha_hora_str:
            ahora = datetime.now()
            self.dia = ahora.day
            self.mes = ahora.month
            self.anio = ahora.year
            self.hora = ahora.hour
            self.minuto = ahora.minute
        else:
            if not self.es_fecha_hora_valida(fecha_hora_str):
                raise ValueError('Formato no válido. Debe ser "dd/mm/aaaa HH:MM"')
            fecha_str, hora_str = fecha_hora_str.strip().split()
            self.dia, self.mes, self.anio = map(int, fecha_str.split('/'))
            self.hora, self.minuto = map(int, hora_str.split(':'))

    def es_fecha_hora_valida(self, fecha_hora: str) -> bool:
        patron = r'^(0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/\d{4} ([01]\d|2[0-3]):([0-5]\d)$'
        return re.match(patron, fecha_hora) is not None

    def __str__(self):
        return f"{self.dia:02d}/{self.mes:02d}/{self.anio} {self.hora:02d}:{self.minuto:02d}"

    def es_menor_que(self, otra_fecha):
        if self.anio < otra_fecha.anio:
            return True
        if self.anio == otra_fecha.anio and self.mes < otra_fecha.mes:
            return True
        if self.anio == otra_fecha.anio and self.mes == otra_fecha.mes and self.dia < otra_fecha.dia:
            return True
        if (self.anio, self.mes, self.dia) == (otra_fecha.anio, otra_fecha.mes, otra_fecha.dia):
            if (self.hora, self.minuto) < (otra_fecha.hora, otra_fecha.minuto):
                return True
        return False

# --- MENÚ ---

class Menu:
    def __init__(self, opciones: list[str]):
        self.opciones = opciones

    def mostrar(self):
        print("\n--- Menú ---")
        for i in range(len(self.opciones)):
            print(f"{i+1} - {self.opciones[i]}")

    def pedir_opcion(self) -> int:
        while True:
            try:
                seleccion = int(input("Seleccione una opción: "))
                if 1 <= seleccion <= len(self.opciones):
                    return seleccion
                else:
                    print("Opción fuera de rango.")
            except ValueError:
                print("Debe ingresar un número entero válido.")

class Pasajero:
    def __init__(self, dni: str, nombre: str, nacionalidad: str):
        if not dni.isdigit() or len(dni) < 7:
            raise ValueError(
                "El DNI debe ser numérico y tener al menos 7 dígitos.")
        self.dni = dni
        self.nombre = nombre
        self.nacionalidad = nacionalidad

    def __repr__(self):
        return (f"{'':=^35}\n"
                f"{'Nombre: ' + self.nombre.title():^35}\n"
                f"{'DNI: ' + self.dni:^35}\n"
                f"{'Nacionalidad: ' + self.nacionalidad.capitalize():^35}\n"
                f"{'':=^35}\n")

class Vuelo:
    def __init__(self, nro_vuelo:int, origen: str, destino: str, fecha_salida: FechaHora, fecha_llegada: FechaHora):
        if not prov_valida(origen):
            raise ValueError ("El destino de origen no es válido. Debe ser una provincia argentina.")
        if not prov_valida(destino):
            raise ValueError ("El destino no es válido. Debe ser una provincia argentina.")
        if destino == origen:
            raise ValueError ("El destino no puede ser igual a la provinicia de origen.")
        if fecha_llegada.es_menor_que(fecha_salida):
            raise ValueError("La fecha de legada no puede ser anterior a la fecha de salida.")
        if nro_vuelo < 0:
            raise ValueError("El número de vuelo no puede ser menor a 0.")
        self.origen = origen
        self.destino = destino
        self.fecha_salida = fecha_salida
        self.fecha_llegada = fecha_llegada
        self.nro_vuelo = nro_vuelo

    def __repr__(self):
        return (f"{'':=^35}\n"
                f"{'Número de vuelo: ' + str(self.nro_vuelo):^35}\n"
                f"{'Provincia de origen: ' + self.origen:^35}\n"
                f"{'Provincia de destino: ' + self.destino:^35}\n"
                f"{'Fecha y hora de salida: ' + str(self.fecha_salida):^35}\n"
                f"{'Fecha y hora de llegada: ' + str(self.fecha_llegada):^35}\n"
                f"{'':=^35}\n")

class Reserva:
    def __init__(self, pasajero: Pasajero, vuelo: Vuelo, fecha_reserva: FechaHora):
        if not isinstance(pasajero, Pasajero):
            raise ValueError("El pasajero ingresado es incorrecto.")
        if not isinstance(vuelo, Vuelo):
            raise ValueError("El vuelo debe ser válido.")
        if not isinstance(fecha_reserva, FechaHora):
            raise ValueError("La fecha y hora debe ser válida.")
        self.pasajero = pasajero
        self.vuelo = vuelo
        self.fecha_reserva = fecha_reserva

    def __repr__(self):
        return (f"{'':=^35}\n"
                f"{'Nombre del pasajero: ' + self.pasajero.nombre:^35}\n"
                f"{'DNI del pasajero: ' + self.pasajero.dni:^35}\n"
                f"{'Salida del vuelo reservado: ' + self.vuelo.origen.title():^35}\n"
                f"{'Destino del vuelo reservado: ' + self.vuelo.destino.title():^35}\n"
                f"{'Fecha y hora de la reserva: ' + str(self.fecha_reserva):^35}\n"
                f"{'':=^35}\n")

# GESTORES DE VUELOS, RESERVAS Y PASAJEROS
class GestorDePasajeros:
    def __init__(self, archivo: str):
        self.archivo = archivo
        self.pasajeros = self._cargar()

    def _cargar(self):
        if not os.path.exists(self.archivo):
            return []
        try:
            with open(self.archivo, "rb") as f:
                return pickle.load(f)
        except (EOFError, pickle.UnpicklingError):
            return []

    def _guardar(self):
        with open(self.archivo, "wb") as f:
            pickle.dump(self.pasajeros, f)

    def _buscar_por_dni(self, dni: str):
        for pasajero in self.pasajeros:
            if pasajero.dni == dni:
                return pasajero
        return None

    def _input_dni(self, mensaje="Ingrese el DNI: ") -> str | None:
        dni = input(mensaje).strip()
        if not dni.isdigit() or len(dni) < 7:
            print("DNI inválido. Debe ser numérico y tener al menos 7 dígitos.")
            return None
        return dni

    def buscar_pasajero(self):
        dni = self._input_dni()
        if dni is None:
            return
        pasajero = self._buscar_por_dni(dni)
        if pasajero:
            print(pasajero)
        else:
            print("Pasajero no encontrado.")

    def listar_pasajeros(self):
        if not self.pasajeros:
            print("No hay pasajeros para mostrar.")
            return
        for c in self.pasajeros:
            print(c)

    def agregar_pasajero(self):
        dni = self._input_dni("Nuevo DNI: ")
        if dni is None:
            return
        if self._buscar_por_dni(dni):
            print(f"Ya existe un pasajero con el DNI N°{dni}.")
            return
        nombre = input("Nombre: ").strip()
        if not nombre:
            print("El nombre no puede estar vacío.")
            return
        nacionalidad = input("Nacionalidad del pasajero: ")
        if not nacionalidad:
            print("La nacionalidad no puede estar vacía.")
            return
        pasajero = Pasajero(dni, nombre, nacionalidad)
        self.pasajeros.append(pasajero)
        self._guardar()
        print("Pasajero agregado.")

    def mod_pasajero(self):
        dni = self._input_dni()
        if dni is None:
            return
        pasajero = self._buscar_por_dni(dni)
        if not pasajero:
            print("Pasajero no encontrado.")
            return
        nuevo_nombre = input(f"Nuevo nombre ({pasajero.nombre}): ")
        pasajero.nombre = nuevo_nombre
        nacionalidad = input(f"Nueva nacionalidad ({pasajero.nacionalidad}): ")
        self._guardar()
        print("Pasajero modificado.")

    def delete_pasajero(self):
        self.listar_pasajeros()
        dni = self._input_dni()
        if dni is None:
            return
        pasajero = self._buscar_por_dni(dni)
        if not pasajero:
            print("Pasajero no encontrado.")
            return
        print(f"{'':=^35}")
        print(f"{'¿Seguro que desea eliminar el pasajero?':^35}")
        print(f"{'':=^35}")
        conf = input("(S/N):").lower()
        if conf == "s":
            self.pasajeros.remove(pasajero)
            self._guardar()
            print("Pasajero eliminado.")

    def guardar(self):
        self._guardar()
        print("Cambios guardados.")

class GestorDeVuelos:
    def __init__(self, archivo: str):
        self.archivo = archivo
        self.vuelos = self._cargar()

    def _cargar(self):
        if not os.path.exists(self.archivo):
            return []
        try:
            with open(self.archivo, "rb") as f:
                return pickle.load(f)
        except (EOFError, pickle.UnpicklingError):
            return []

    def _guardar(self):
        with open(self.archivo, "wb") as f:
            pickle.dump(self.vuelos, f)

    def agregar_vuelo(self):
        nro_vuelo = len(self.vuelos) + 1
        origen = input("Ingrese el lugar de origen: ").strip()
        if not prov_valida(origen):
            print("El origen no es válido.")
            return
        destino = input("Ingrese el lugar de destino: ").strip()
        if not prov_valida(destino):
            print("El destino no es válido.")
            return
        # pido fechas y valido formato xq necesito str para crear el objeto FechaHora
        fecha_salida_str = input("Ingrese fecha y hora de salida (dd/mm/aaaa HH:MM): ").strip()
        if not FechaHora().es_fecha_hora_valida(fecha_salida_str):
            print("Formato de fecha de salida inválido.")
            return
        fecha_llegada_str = input("Ingrese fecha y hora de llegada (dd/mm/aaaa HH:MM): ").strip()
        if not FechaHora().es_fecha_hora_valida(fecha_llegada_str):
            print("Formato de fecha de llegada inválido.")
            return
        fecha_salida = FechaHora(fecha_salida_str)
        fecha_llegada = FechaHora(fecha_llegada_str)
        try:
            nuevo_vuelo = Vuelo(nro_vuelo, origen, destino, fecha_salida, fecha_llegada)
        except ValueError as e:
            print(f"Error al crear el vuelo: {e}")
            return
        self.vuelos.append(nuevo_vuelo)
        self._guardar()
        print("Vuelo agregado con éxito.")

    def listar_vuelos(self):
        if not self.vuelos:
            print("No hay vuelos para mostrar.")
            return
        for c in self.vuelos:
            print(c)

    def mod_vuelo(self):
        self.listar_vuelos()
        vuelo = self.buscar_vuelo()
        if not vuelo:
            print("Número de vuelo inválido")
            return
        nuevo_destino = input(f"Nuevo destino ({vuelo.destino}): ").strip()
        if not prov_valida(nuevo_destino):
            print(f"Destino no válido. La reserva conseva el destino a {vuelo.destino}.")
        else:
            vuelo.destino = nuevo_destino
        nuevo_origen = input(f"Nuevo origen ({vuelo.origen}): ").strip()
        if not prov_valida(nuevo_origen):
            print(f"Lugar de salida no válido. La reserva coserva la salida en {vuelo.origen}.")
        else:
            vuelo.origen = nuevo_origen
        #mod de fechas de salida y llegada #pide un str y lo ingresa en FechaHora reasignando en vuelo.fecha
        nueva_f_salida = input(f"Ingrese nueva fecha y hora de salida ({vuelo.fecha_salida}): ")
        if not FechaHora.es_fecha_hora_valida(nueva_f_salida):
            print(f"Fecha de salida inválida. NO se modificó.")
        else:
            vuelo.fecha_salida = FechaHora(nueva_f_salida)
        nueva_f_llegada = input(f"Ingrese nueva fecha y hora de llegada ({vuelo.fecha_llegada}): ")
        if not FechaHora.es_fecha_hora_valida(nueva_f_llegada):
            print("Fecha de llegada inválida. NO se modificó.")
        else:
            vuelo.fecha_llegada = FechaHora(nueva_f_llegada)
        #tengo que verificar que no sea anterior la salida (coherencia lógica)
        if vuelo.fecha_llegada.es_menor_que(vuelo.fecha_salida):
            print("La fecha de llegada no puede ser anterior a la fecha de salida. NO se modificó la fecha.")
        self._guardar()
        print("Vuelo modificado.")

    def delete_vuelo(self):
        self.listar_vuelos()
        nro_vuelo = int(input("Ingrese el número de vuelo: "))
        if not nro_vuelo:
            print ("Número de vuelo inválido")
            return
        vuelo = None
        for v in self.vuelos:
            if v.nro_vuelo == nro_vuelo:
                print("Vuelo no encontrado.")
                break
        if not vuelo:
            print("Vuelo no encontrado.")
            return
        print(f"{'':=^35}")
        print(f"{'¿Seguro que desea eliminar el vuelo?':^35}")
        print(f"{'':=^35}")
        conf = input("(S/N):").lower()
        if confirmar == "s":
            self.vuelos.remove(vuelo)
            self._guardar()
            print("Vuelo eliminado exitosamente.")

    def guardar(self):
        self._guardar()
        print("Cambios guardados.")

    def buscar_vuelo(self):
        if not self.vuelos:
            print ("No hay vuelos agregados")
            return None
        nro_vuelo = int(input("Ingrese el número de vuelo: "))
        if not nro_vuelo:
            print("Número de vuelo inválido.")
        for c in self.vuelos:
            if c.nro_vuelo == nro_vuelo:
                return c
        print("Vuelo no encontrado.")
        return None

class GestorDeReservas:
    def __init__(self, archivo: str, gestor_vuelos: GestorDeVuelos, gestor_pasajeros: GestorDePasajeros):
        self.archivo = archivo
        self.gestor_vuelos = gestor_vuelos
        self.gestor_pasajeros = gestor_pasajeros
        self.reservas: list[Reserva] = self._cargar()

    def _cargar(self):
        if not os.path.exists(self.archivo):
            return []
        try:
            with open(self.archivo, "rb") as f:
                return pickle.load(f)
        except (EOFError, pickle.UnpicklingError):
            return []

    def listar_reservas(self):
        if not self.reservas:
            print("No hay reservas para mostrar.")
            return
        for c in self.reservas:
            print(c)

    def nueva_reserva(self):
        dni = self.gestor_pasajeros._input_dni("Ingrese el DNI del pasajero: ")
        if not dni:
            print ("El DNI no es válido.")
            return
        pasajero = self.gestor_pasajeros._buscar_por_dni(dni)
        if not pasajero:
            print("El pasajero no existe. Debe añadirlo desde el menú de pasajeros.")
            return
        vuelo = self.gestor_vuelos.buscar_vuelo()
        if not vuelo:
            print("El vuelo no existe. Debe ingresar otro o añadirlo desde el menú de vuelo.")
            return
        fecha_reserva = FechaHora()
        nueva_reserva = Reserva(pasajero, vuelo, fecha_reserva)
        self.reservas.append(nueva_reserva)
        self._guardar()
        print("Vuelo agregado con éxito.")

    def guardar(self):
        self._guardar()
        print("Cambios guardados.")

    def _guardar(self):
        with open(self.archivo, "wb") as f:
            pickle.dump(self.reservas, f)

    def buscar_reservas_por_pasajero(self):
        reservas_pasajero = []
        dni = self.gestor_pasajeros._input_dni("Ingrese el DNI del pasajero: ")
        if not dni:
            return []
        pasajero = self.gestor_pasajeros._buscar_por_dni(dni)
        if not pasajero:
            print("No existe el pasajero solicitado.")
            return []
        for r in self.reservas:
            if r.pasajero.dni == dni:
                reservas_pasajero.append(r)
        if not reservas_pasajero:
            print("El pasajero no tiene reservas registradas.")
        return reservas_pasajero

    def buscar_reservas_por_vuelo(self):
        reservas_vuelo = []
        vuelo = self.gestor_vuelos.buscar_vuelo()
        if not vuelo:
            print("No existe el vuelo solicitado.")
            return []
        for r in self.reservas:
            if r.vuelo.nro_vuelo == vuelo.nro_vuelo:
                reservas_vuelo.append(r)
        if not reservas_vuelo:
            print("No hay reservas asociadas a este vuelo.")
        return reservas_vuelo

    def mod_reserva(self):
        reservas_pasajero = self.buscar_reservas_por_pasajero()
        if not reservas_pasajero:
            print("No hay reservas hechas por el pasajero.")
            return
        print(f"{'RESERVAS DEL PASAJERO:':^35}")
        for i, res in enumerate(reservas_pasajero, 1):
            print(f"{i}. {res}")
        try:
            indice = int(input("Seleccione el número de reserva a modificar: "))
            if not (1 <= indice <= len(reservas_pasajero)):
                print("Opción inválida.")
                return
        except ValueError:
            print("Debe ingresar un número válido.")
            return
        reserva_modificar = reservas_pasajero[indice - 1]
        print(f"{'Modificar reserva':^35}")
        print("Seleccione el nuevo vuelo para esta reserva (Enter para mantener el actual):")
        nuevo_vuelo = self.gestor_vuelos.buscar_vuelo()
        if nuevo_vuelo:
            confirmar_vuelo = input(
                f"¿Desea cambiar el vuelo actual (N°{reserva_modificar.vuelo.nro_vuelo}) por el vuelo N°{nuevo_vuelo.nro_vuelo}? (S/N): ").lower()
            if confirmar_vuelo == "s":
                reserva_modificar.vuelo = nuevo_vuelo
                print("Vuelo actualizado.")
        else:
            print("NO se modificó el vuelo.")
        confirmar_fecha = input("¿Desea modificar la fecha de reserva? (S/N): ").lower()
        if confirmar_fecha == "s":
            try:
                nueva_fecha_str = input("Ingrese la nueva fecha y hora (dd/mm/aaaa HH:MM): ").strip()
                if not FechaHora.es_fecha_hora_valida(nueva_fecha_str):
                    print("Formato de fecha inválido.")
                    return
                nueva_fecha = FechaHora(nueva_fecha_str)
                reserva_modificar.fecha_reserva = nueva_fecha
                print("Fecha de reserva actualizada.")
            except ValueError as e:
                print(f"Error: {e}")
                return
        self._guardar()
        print("Reserva modificada exitosamente.")

    def listar_reservas_x_pasajero(self):
        reservas = self.buscar_reservas_por_pasajero()
        if reservas:
            print(f"{'RESERVAS DEL PASAJERO:':^35}")
            for res, c in enumerate(reservas, 1):
                print(f"{res}: {c}")
        else:
            print("El pasajero no tiene reservas hechas.")

    def listar_reservas_x_vuelo(self):
        reservas = self.buscar_reservas_por_vuelo()
        if reservas:
            print(f"{'RESERVAS DEL VUELO:':^35}")
            for res, c in enumerate(reservas, 1):
                print(f"{res}: {c}")
        else:
            print("El vuelo no tiene reservas hechas.")

    def delete_reserva(self):
        while True:
            print("1: Buscar reservas por pasajero")
            print("2: Buscar reservas por vuelo")
            print("3: Cancelar")
            try:
                opc = int(input("Ingrese la opción de búsqueda elegida: "))
            except ValueError:
                print("Debe ingresar un número válido.")
                continue
            if opc == 1:
                reservas = self.buscar_reservas_por_pasajero()
            elif opc == 2:
                reservas = self.buscar_reservas_por_vuelo()
            elif opc == 3:
                print("Eliminación cancelada. Volviendo al menú anterior.")
                break
            else:
                print("Opción incorrecta. Intente nuevamente.")
                continue
            if not reservas:
                print("No hay reservas para eliminar.")
                continue  # no hay resultados y vuelve al menú de opciones de búsqueda
            print(f"{'RESERVAS DEL PASAJERO:':^35}")
            for i, r in enumerate(reservas, 1):
                print(f"{i}. {r}")
            try:
                elim = int(input("Ingrese el número de reserva que desea eliminar: "))
                if not (1 <= elim <= len(reservas)):
                    print("No existe el número de reserva ingresada.")
                    continue
            except ValueError:
                print("Debe ingresar un número válido.")
                continue
            reserva_a_eliminar = reservas[elim - 1]
            print(f"{'':=^35}")
            print(f"{'¿Seguro que desea eliminar la reserva?':^35}")
            print(f"{'':=^35}")
            conf = input("(S/N):").lower()
            if conf == "s":
                try:
                    self.reservas.remove(reserva_a_eliminar) #borra de la lista GLOBAL de reservas
                    self._guardar()
                    print("Reserva eliminada exitosamente.")
                except ValueError:
                    print("Error al encontrar y eliminar la reserva.")
            else:
                print("Operación cancelada.")
            break


def menu_pasajeros(gestor_pasajeros: GestorDePasajeros):
    menu = Menu(["Añadir nuevo pasajero",
                 "Buscar pasajero",
                 "Modidficar pasajero",
                 "Listar pasajeros",
                 "Elimimar pasajero",
                 "Guardar cambios",
                 "Volver al menú principal"])

    while True:
        menu.mostrar()
        opcion = menu.pedir_opcion()
        if opcion == 1:
            gestor_pasajeros.agregar_pasajero()
        elif opcion == 2:
            gestor_pasajeros.buscar_pasajero()
        elif opcion == 3:
            gestor_pasajeros.mod_pasajero()
        elif opcion == 4:
            gestor_pasajeros.listar_pasajeros()
        elif opcion == 5:
            gestor_pasajeros.delete_pasajero()
        elif opcion == 6:
            gestor_pasajeros.guardar()
        else:
            break

def menu_vuelos(gestor_vuelos: GestorDeVuelos):
    menu = Menu(["Añadir nuevo vuelo",
                 "Buscar con número de vuelo",
                 "Modidficar vuelo",
                 "Listar vuelos",
                 "Elimimar vuelos",
                 "Guardar cambios",
                 "Volver al menú principal"])

    while True:
        menu.mostrar()
        opcion = menu.pedir_opcion()
        if opcion == 1:
            gestor_vuelos.agregar_vuelo()
        elif opcion == 2:
            gestor_vuelos.buscar_vuelo()
        elif opcion == 3:
            gestor_vuelos.mod_vuelo()
        elif opcion == 4:
            gestor_vuelos.listar_vuelos()
        elif opcion == 5:
            gestor_vuelos.delete_vuelo()
        elif opcion == 6:
            gestor_vuelos.guardar()
        else:
            break

def menu_reservas(gestor_reservas: GestorDeReservas):
    menu = Menu(["Añadir nueva reserva",
                 "Modidficar reserva",
                 "Listar reservas",
                 "Listar reservas de un pasajero",
                 "Listar reservas de un vuelo",
                 "Elimimar reserva",
                 "Guardar cambios",
                 "Volver al menú principal"])

    while True:
        menu.mostrar()
        opcion = menu.pedir_opcion()
        if opcion == 1:
            gestor_reservas.nueva_reserva()
        elif opcion == 2:
            gestor_reservas.mod_reserva()
        elif opcion == 3:
            gestor_reservas.listar_reservas()
        elif opcion == 4:
            gestor_reservas.listar_reservas_x_pasajero()
        elif opcion == 5:
            gestor_reservas.listar_reservas_x_vuelo()
        elif opcion == 6:
            gestor_reservas.delete_reserva()
        elif opcion == 7:
            gestor_reservas.guardar()
        else:
            break

def main():
    gestor_pasajeros = GestorDePasajeros("pasajeros.bin") #Gestor de pasajeros en una variable, recibe un archivo
    gestor_vuelos = GestorDeVuelos("vuelos.bin")
    gestor_reservas = GestorDeReservas("reservas.bin", gestor_vuelos, gestor_pasajeros) #gestor de reservas qeu recibe un archivo, un gestor de vuelos y un gestor de reservas

    menu_principal = Menu([
        "Gestión de Pasajeros",
        "Gestión de Vuelos",
        "Gestión de Reservas",
        "Salir"
    ])

    while True:
        menu_principal.mostrar()
        opcion = menu_principal.pedir_opcion()
        if opcion == 1:
            menu_pasajeros(gestor_pasajeros)
        elif opcion == 2:
            menu_vuelos(gestor_vuelos)
        elif opcion == 3:
            menu_reservas(gestor_reservas)
        elif opcion == 4:
            print("Saliendo del programa...")
            break

main()
