# ==============================================================================
# ARCHIVO: main.py
# Propósito: Servidor API que conecta la página web con la clase CuentaBancaria.
# ==============================================================================

from fastapi import FastAPI, HTTPException
# CORSMiddleware permite que nuestro archivo index.html (abierto en el navegador)
# tenga permiso para comunicarse con este servidor Python sin ser bloqueado.
from fastapi.middleware.cors import CORSMiddleware
# BaseModel sirve para definir qué estructura de datos esperamos recibir desde la web.
from pydantic import BaseModel

# Importamos nuestra clase desde el archivo banco.py
from banco import CuentaBancaria

from fastapi.responses import FileResponse


# Creamos la aplicación de FastAPI.
app = FastAPI(title="API Cajero Web")

# Ruta principal para mostrar la página web
@app.get("/")
def mostrar_web():
    return FileResponse("index.html")


# Configuramos los permisos de acceso (CORS).
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Permite peticiones desde cualquier origen local.
    allow_methods=["*"],   # Permite métodos GET, POST, etc.
    allow_headers=["*"],
)

# ==============================================================================
# 1. BASE DE DATOS SIMULADA EN MEMORIA
# ==============================================================================
base_datos_cuentas = {
    "1001": CuentaBancaria(titular="Ana López", nip="1234", saldo_inicial=2500.00),
    "1002": CuentaBancaria(titular="Carlos Ruiz", nip="4321", saldo_inicial=800.50),
}

# ==============================================================================
# 2. MOLDES DE DATOS (ESQUEMAS PYDANTIC)
# ==============================================================================
# Estas clases validan que los datos que envía JavaScript vengan en el formato correcto.

class DatosLogin(BaseModel):
    numero_cuenta: str
    nip: str

class DatosOperacion(BaseModel):
    numero_cuenta: str
    monto: float

# ==============================================================================
# 3. RUTAS O ENDPOINTS DE LA API
# ==============================================================================

@app.post("/login")
def iniciar_sesion(datos: DatosLogin):
    """Recibe cuenta y NIP desde el formulario web y valida el acceso."""
    cuenta = base_datos_cuentas.get(datos.numero_cuenta)

    # Si la cuenta no existe o el NIP es incorrecto, devolvemos error HTTP 401 (No autorizado).
    if not cuenta or not cuenta.verificar_nip(datos.nip):
        raise HTTPException(status_code=401, detail="Cuenta o NIP incorrectos.")

    # Si todo es correcto, devolvemos los datos iniciales de la cuenta en formato JSON.
    return {
        "mensaje": "Acceso concedido",
        "numero_cuenta": datos.numero_cuenta,
        "titular": cuenta.titular,
        "saldo": cuenta.consultar_saldo(),
        "historial": cuenta.historial
    }


@app.post("/depositar")
def depositar_dinero(datos: DatosOperacion):
    """Recibe el número de cuenta y el monto a depositar."""
    cuenta = base_datos_cuentas.get(datos.numero_cuenta)

    if not cuenta:
        raise HTTPException(status_code=404, detail="Cuenta no encontrada.")

    # Llamamos al método .depositar() de tu clase CuentaBancaria.
    if cuenta.depositar(datos.monto):
        return {
            "mensaje": f"Depósito de ${datos.monto:.2f} exitoso.",
            "saldo": cuenta.consultar_saldo(),
            "historial": cuenta.historial
        }
    else:
        raise HTTPException(status_code=400, detail="El monto debe ser mayor a cero.")


@app.post("/retirar")
def retirar_dinero(datos: DatosOperacion):
    """Recibe el número de cuenta y el monto a retirar."""
    cuenta = base_datos_cuentas.get(datos.numero_cuenta)

    if not cuenta:
        raise HTTPException(status_code=404, detail="Cuenta no encontrada.")

    # Llamamos al método .retirar() de tu clase CuentaBancaria.
    if cuenta.retirar(datos.monto):
        return {
            "mensaje": f"Retiro de ${datos.monto:.2f} exitoso.",
            "saldo": cuenta.consultar_saldo(),
            "historial": cuenta.historial
        }
    else:
        raise HTTPException(status_code=400, detail="Fondos insuficientes o monto inválido.")
