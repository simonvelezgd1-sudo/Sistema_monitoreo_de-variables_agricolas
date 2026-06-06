import random
import time
from datetime import datetime
import psycopg2

# ==========================================
# 1. CLASES DE SENSORES
# ==========================================
class Sensor:
    def __init__(self, ID, Nombre):
        self.ID = ID
        self.Nombre = Nombre
        self.tipo = "generico"
        
    def Tomar_lectura(self):
        pass
    
class SensorPh(Sensor):
    def __init__(self, ID, Nombre):
        super().__init__(ID, Nombre)
        self.tipo ="Ph"
        
    def Tomar_lectura(self): 
         lectura = random.uniform(5.5, 6.5)
         return round(lectura, 2)
            
class SensorTemperatura(Sensor):
    def __init__(self, ID, Nombre):
        super().__init__(ID, Nombre)
        self.tipo = "Temperatura"
        
    def Tomar_lectura(self): 
        lectura = random.uniform(15, 20)
        return round(lectura, 2)
    
class SensorHumedad(Sensor):
    def __init__(self, ID, Nombre):
        super().__init__(ID, Nombre) 
        self.tipo = "Humedad"
        
    def Tomar_lectura(self): 
        lectura = random.uniform(60, 80)
        return round(lectura, 2)

# ==========================================
# 2. GESTOR DE BASE DE DATOS
# ==========================================
class GestorPostgress:
    def __init__(self):
        self.config = {
            "dbname": "simon_db",
            "user": "simon",
            "password": "simon123",
            "host": "localhost",
            "port": "5432"
        }
        
    def insertar_lectura(self, fecha, nombre, tipo, valor):
        try:
            conn = psycopg2.connect(**self.config)
            cur = conn.cursor()
            query = "INSERT INTO lecturas (fecha, sensor_nombre, tipo, valor) VALUES (%s, %s, %s, %s)"
            cur.execute(query, (fecha, nombre, tipo, valor))
            conn.commit()
            cur.close()
            conn.close()
        except Exception as e:
            print(f"Error conectando a postgres: {e}")

# ==========================================
# 3. CONTROLADOR
# ==========================================
class ControladorInvernadero:
    def __init__(self, gestor):
        self.lista_sensores = []
        self.gestor_db = gestor

    def registrar_sensor(self, sensor_nuevo):
        self.lista_sensores.append(sensor_nuevo)

    def recolectar_datos(self):
        fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        for sensor in self.lista_sensores:
            valor = sensor.Tomar_lectura()
            print(f"El sensor {sensor.Nombre} ({sensor.tipo}) marcó: {valor}")
            self.gestor_db.insertar_lectura(fecha, sensor.Nombre, sensor.tipo, valor)
# Automatizacion
    def iniciar_monitoreo(self, intervalo=5):
        print(F"===Iniciando monitoreo automatico( Cada {intervalo} segundos)====")
        print("Presiona Ctrl + C para detener el programa.\n")
        try:
            while True: self.recolectar_datos()
            print("--------------------------------------------------------")
            print(f"lecturas guardadas. esperando{intervalo}segundo...\n")
            time.sleep(intervalo)
        except KeyboardInterrupt:
            print("\n[!] monitoreo detenido de forma segura.")

# ==========================================
# 4. BLOQUE PRINCIPAL (EJECUCIÓN)
# ==========================================
if __name__ == "__main__":
    mi_gestor = GestorPostgress()
    mi_controlador = ControladorInvernadero(mi_gestor)
    sensor_1 = SensorPh(1, "Tanque_Principal")
    sensor_2 = SensorTemperatura(2, "Ambiente_Norte")
    sensor_3 = SensorHumedad(3, "Suelo_Sur")
    mi_controlador.registrar_sensor(sensor_1)
    mi_controlador.registrar_sensor(sensor_2)
    mi_controlador.registrar_sensor(sensor_3)
    print("--- INICIANDO RECOLECCIÓN Y GUARDADO EN BD ---")
    mi_controlador.recolectar_datos()
    mi_controlador.iniciar_monitoreo(intervalo=5)