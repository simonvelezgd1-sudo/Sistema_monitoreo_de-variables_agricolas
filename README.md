#Sistema de monitoreo de variables agricolas
Descripcion:
Un sistema automatizado que puede medir variables en el medio ambiente, mide Ph, Temperatura, Humedad.
este sistema fue hecho con el ejemplo de un cultivo hidroponico de lechugas en donde este sistema salio con exito al automatizar tarea en tiempo real
subiendo a la bases de datos. Indicando hora, y fecha de cada lectura.
Este es un sistema practico para cualquier cultivo que se necesite medir las variables de sus cultivos


##  Características Principales

* **Monitoreo Automatizado en Tiempo Real:** Implementación de un bucle infinito controlado (`while True`) que recopila lecturas de manera autónoma en intervalos de tiempo configurables.
* **Modelado mediante POO:** Estructura modular que utiliza herencia de clases para representar los diferentes tipos de sensores (pH, Temperatura y Humedad).
* **Persistencia de Datos:** Integración robusta con PostgreSQL para almacenar de forma segura el historial de cada lectura.
* **Trazabilidad Exacta:** Registro automático de la estampa de tiempo (`TIMESTAMP`) indicando la fecha, hora, minuto y segundo exacto de cada medición.
* **Robustez (Manejo de Errores):** Incorporación de bloques `try...except` para la gestión segura de conexiones a la base de datos e interrupciones del sistema (`KeyboardInterrupt`).

---

##  Tecnologías Utilizadas

* **Lenguaje:** Python 3.x
* **Base de Datos:** PostgreSQL
* **Librerías/Drivers:** * `psycopg2` (Conexión y queries de Python a Postgres)
    * `datetime` (Formateo y captura de tiempo del sistema)
    * `random` (Simulación de variaciones físicas en los sensores)
    * `time` (Control de intervalos de automatización)

---

##  Variables Monitoreadas

El sistema actualmente emula y registra tres variables críticas para la salud del cultivo hidropónico:
1.  **Sensor de pH:** Monitorea la acidez del agua (Rango óptimo simulado: 5.5 - 6.5).
2.  **Sensor de Temperatura:** Registra el estado térmico del ambiente en °C.
3.  **Sensor de Humedad:** Mide el porcentaje de humedad relativa en el suelo/sustrato.

---

##  Arquitectura del Código

El proyecto está dividido en tres capas lógicas bien definidas:
* **Clases de Sensores:** Clase padre `Sensor` y subclases hijas (`SensorPh`, `SensorTemperatura`, `SensorHumedad`) que heredan propiedades básicas y especializan el método `Tomar_lectura()`.
* **Gestor de Base de Datos (`GestorPostgress`):** Clase encargada exclusivamente de la configuración, apertura, inserción de datos (`INSERT INTO`) y cierre seguro de conexiones con PostgreSQL.
* **Controlador (`ControladorInvernadero`):** El cerebro del software. Se encarga de registrar los sensores disponibles, coordinar las lecturas en bucle y activar el almacenamiento persistente.
