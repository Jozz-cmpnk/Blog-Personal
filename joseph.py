import serial
import time
from pynput import keyboard

# Configuración del puerto serie
esp32 = serial.Serial('COM11', 115200, timeout=1)
time.sleep(2)  # espera a que el ESP32 reinicie

# Diccionario de comandos para el ESP32
comandos = {
    'w': 'ADELANTE',
    's': 'ATRAS',
    'a': 'IZQUIERDA',
    'd': 'DERECHA',
    ' ': 'ALTO'
}

# Estado actual del robot
estado_robot = "ALTO"
def enviar_comando(comando):
    global estado_robot
    if comando != estado_robot:  # Solo envía si camb
        esp32.write((comando + "\n").encode())
        print(f"➡️ Enviado: {comando}")
        estado_robot = comando

# Detectar teclas presionadas
def on_press(key):
    try:
        if key.char in comandos:
            enviar_comando(comandos[key.char])
    except AttributeError:
        if key == keyboard.Key.space:  # Barra espaciadora
            enviar_comando("ALTO")

# Detectar cuando se suelta la tecla → el robot se queda en reposo
def on_release(key):
    enviar_comando("ALTO")
    if key == keyboard.Key.esc:
        # Finalizar el programa con ESC
        enviar_comando("ALTO")
        return False

# Iniciar listener de teclado
print("✅ Control del robot con teclado (WASD + Espacio para parar, ESC para salir)")
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()