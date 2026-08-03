# Sistema de Gestión de Reservas de Pasajeros en Vuelos

## Descripción

Este proyecto es un sistema de gestión de reservas de pasajeros y vuelos desarrollado en Python. Permite administrar pasajeros, vuelos y sus correspondientes reservas con validaciones robustas y persistencia de datos.

## Características

### 1. **Gestión de Pasajeros**
- Crear, buscar, modificar y eliminar pasajeros
- Validación de DNI (numérico, mínimo 7 dígitos)
- Almacenamiento de información personal: nombre y nacionalidad
- Búsqueda por DNI

### 2. **Gestión de Vuelos**
- Crear y administrar vuelos entre provincias argentinas
- Validación de origen y destino (deben ser provincias válidas)
- Control de fechas y horas de salida/llegada
- Número de vuelo único para cada vuelo

### 3. **Gestión de Reservas**
- Realizar reservas asociando pasajeros con vuelos
- Registro de fecha y hora de reserva
- Validaciones de integridad referencial

### 4. **Persistencia de Datos**
- Almacenamiento de datos en archivos binarios usando `pickle`
- Carga automática de datos al iniciar
- Guardado automático de cambios


### Clases

#### `FechaHora`
Gestiona fechas y horas con formato `dd/mm/aaaa HH:MM`.
- Validación mediante expresiones regulares
- Uso de hora actual por defecto
- Comparación entre fechas

#### `Pasajero`
Representa un pasajero con:
- DNI (validado)
- Nombre
- Nacionalidad

#### `Vuelo`
Representa un vuelo con:
- Número de vuelo
- Provincia de origen
- Provincia de destino
- Fecha y hora de salida
- Fecha y hora de llegada
- Validaciones: provincias válidas, fechas coherentes

#### `Reserva`
Vincula un pasajero con un vuelo:
- Información del pasajero
- Información del vuelo
- Fecha y hora de la reserva

#### Gestores
- `GestorDePasajeros`: Administra el CRUD de pasajeros
- `GestorDeVuelos`: Administra el CRUD de vuelos
- `GestorDeReservas`: Administra el CRUD de reservas

### Clase `Menu`
Maneja la interfaz de usuario textual con:
- Visualización de opciones
- Validación de selecciones numéricas

## Validaciones

El sistema incluye validaciones para:
- **DNI**: Numérico, mínimo 7 dígitos
- **Provincias**: Solo provincias argentinas válidas
- **Fechas**: Formato correcto (dd/mm/aaaa HH:MM)
- **Vuelos**: Origen ≠ Destino, fecha llegada ≥ fecha salida
- **Datos requeridos**: No acepta campos vacíos

## Provincias Soportadas

El sistema reconoce las 23 provincias argentinas:
Buenos Aires, Catamarca, Chaco, Chubut, Córdoba, Corrientes, Entre Ríos, Formosa, Jujuy, La Pampa, La Rioja, Mendoza, Misiones, Neuquén, Río Negro, Salta, San Juan, San Luis, Santa Cruz, Santa Fe, Santiago del Estero, Tierra del Fuego y Tucumán.

**Nota**: El sistema normaliza las búsquedas removiendo tildes, por lo que "Cordoba" y "Córdoba" se consideran válidos.

## Funcionalidades del Menú

El sistema presenta un menú interactivo con opciones para:
1. Gestionar pasajeros (agregar, buscar, listar, modificar, eliminar)
2. Gestionar vuelos (agregar, buscar, listar, modificar, eliminar)
3. Gestionar reservas (crear, buscar, listar, cancelar)
4. Salir del programa

## Almacenamiento de Datos

Los datos se persisten en archivos binarios (formato pickle):
- `pasajeros.pkl`: Base de datos de pasajeros
- `vuelos.pkl`: Base de datos de vuelos
- `reservas.pkl`: Base de datos de reservas

## Capturas

## Menú principal

![Menú principal](capturas/menu_principal.png)

## Gestor de Pasajeros
![Gestor de Pasajeros](capturas/gestor_pasajeros.png)

## Buscar pasajero

![Buscar pasajero](capturas/buscar_pasajero.png)

## Gestor de Vuelos

![Gestor de Vuelos](capturas/gestor_vuelos.png)

## Agregar un vuelo

![Agregar vuelo](capturas/aniadir_vuelo.png)

## Gestor de Reservas

![Gestor de reservas](capturas/gestor_reservas.png)

## Listado de reservas

![Listado de reservas](capturas/listar_reservas.png)

## Autor

**Báez, Nancy Victoria**
