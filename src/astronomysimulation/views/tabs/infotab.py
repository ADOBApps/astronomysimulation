from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QGroupBox, QLabel, QSlider, QDoubleSpinBox,
                               QTabWidget, QPushButton, QSizePolicy, QTextEdit, 
                               QFrame, QScrollArea, QGridLayout)

class InfoTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        scroll_layout = QVBoxLayout(content)

        # Información de comparación esférica
        intro_group = QGroupBox("Introducción a la Comparación Esférica")
        intro_layout = QVBoxLayout()
        intro_info = QLabel()
        intro_info.setText("""
        <h3>Herramienta de Comparación de Coordenadas Esféricas</h3>
        <p>Esta aplicación fue desarrollada para visualizar y comparar coordenadas esféricas 
        (latitud, longitud y altitud) en un modelo 3D de la Tierra.</p>
        
        <h3>Transformación de Coordenadas y Cálculos</h3>
        
        <h4>1. Conversión de Grados-Minutos-Segundos a Grados Decimales</h4>
        <p>Fórmula: Grados + (Minutos/60) + (Segundos/3600)</p>
        <p>Ejemplo: 40°42'51" = 40 + (42/60) + (51/3600) = 40.7142°</p>
        
        <h4>2. Conversión de Grados a Radianes</h4>
        <p>Fórmula: Radianes = Grados × π / 180</p>
        <p>Ejemplo: 40.7142° = 40.7142 × π / 180 ≈ 0.7107 rad</p>
        
        <h4>3. Cálculo de Coordenadas Cartesianas 3D</h4>
        <p>Radio efectivo: R_efectivo = Radio_Tierra + Altitud</p>
        <p>Coordenadas:</p>
        <ul>
            <li>X = R_efectivo × cos(Latitud) × cos(Longitud)</li>
            <li>Y = R_efectivo × cos(Latitud) × sin(Longitud)</li>
            <li>Z = R_efectivo × sin(Latitud)</li>
        </ul>
        
        <h4>4. Cálculo de Distancia (Fórmula de Haversine)</h4>
        <p>Para dos puntos con coordenadas (lat1, lon1) y (lat2, lon2):</p>
        <p>a = sin²(Δlat/2) + cos(lat1) × cos(lat2) × sin²(Δlon/2)</p>
        <p>c = 2 × atan2(√a, √(1−a))</p>
        <p>Distancia = Radio_Tierra × c</p>
        
        <h4>5. Cálculo de Distancia 3D</h4>
        <p>Distancia_3D = √(Distancia_superficie² + Δaltitud²)</p>
        
        <h4>6. Cálculo del Ángulo entre Puntos</h4>
        <p>Producto punto: A·B = X₁X₂ + Y₁Y₂ + Z₁Z₂</p>
        <p>Ángulo = arccos(A·B / (|A|×|B|))</p>
        
        <h3>Tecnologías Utilizadas</h3>
        <ul>
            <li>Python 3.x</li>
            <li>PySide6 para la interfaz gráfica</li>
            <li>Matplotlib para visualizaciones 3D</li>
            <li>NumPy para cálculos matemáticos</li>
        </ul>
        
        <h3>Características de la Aplicación</h3>
        <ul>
            <li>Visualización 3D de coordenadas en una esfera</li>
            <li>Entrada de coordenadas en formato grados-minutos-segundos</li>
            <li>Comparación de altitudes entre dos puntos</li>
            <li>Opciones de visualización configurables</li>
            <li>Cálculo de distancias entre puntos</li>
            <li>Cálculo automático de distancias al cambiar valores</li>
        </ul>
        
        <h3>Instrucciones de Uso</h3>
        <ol>
            <li>Ingresa las coordenadas del primer punto en formato G°M'S"</li>
            <li>Ingresa las coordenadas del segundo punto en formato G°M'S"</li>
            <li>Establece las altitudes en metros</li>
            <li>Observa cómo se calcula automáticamente la distancia</li>
            <li>Haz clic en "Actualizar Visualización" para actualizar la visualización 3D</li>
            <li>Usa los botones de alternar para cambiar la visualización</li>
        </ol>
        
        <h3>Formato de Coordenadas</h3>
        <p>Las coordenadas deben ingresarse en el formato: Grados°Minutos'Segundos"</p>
        <p>Ejemplos válidos: 40°42'51", -74°0'47", 37°48'33"</p>
        
        <h3>Parámetros de la Tierra</h3>
        <ul>
            <li>Radio ecuatorial: 6,378,137 m</li>
            <li>Radio polar: 6,356,752 m</li>
            <li>Radio medio: 6,371,000 m (utilizado en cálculos)</li>
            <li>Circunferencia ecuatorial: 40,075,017 m</li>
        </ul>
        """)
        intro_info.setWordWrap(True)
        intro_layout.addWidget(intro_info)
        intro_group.setLayout(intro_layout)
        scroll_layout.addWidget(intro_group)
        
        # Aristarchus information
        aristarchus_group = QGroupBox("Método de Aristarco")
        aristarchus_layout = QVBoxLayout()
        
        aristarchus_info = QLabel()
        aristarchus_info.setText("""
        <h3>Principio del Método de Aristarco</h3>
        <p>Aristarco de Samos (310-230 a.C.) fue un astrónomo griego que propuso un método para medir 
        las distancias relativas a la Luna y el Sol. Adaptamos su principio para medir el tamaño de una pelota.</p>
        
        <h3>Fórmula Principal</h3>
        <p>La relación proporcional es:</p>
        <p style="text-align: center;">(Diámetro de la Pelota) / (Distancia a la Pelota) = (Diámetro del Círculo) / (Distancia al Círculo)</p>
        <p>Despejando el diámetro de la pelota:</p>
        <p style="text-align: center;">Diámetro de la Pelota = (Diámetro del Círculo × Distancia a la Pelota) / Distancia al Círculo</p>
        
        <h3>Procedimiento</h3>
        <ol>
            <li>Preparar un círculo de cartón de diámetro conocido (∼10 cm)</li>
            <li>Sostener el círculo frente al ojo y alinearlo con la pelota</li>
            <li>Medir la distancia desde el ojo al círculo y desde el ojo a la pelota</li>
            <li>Aplicar la fórmula para calcular el diámetro de la pelota</li>
        </ol>
        
        <h3>Ejemplo de Cálculo</h3>
        <p>Si tenemos un círculo de 10 cm de diámetro a 50 cm del ojo, y la pelota está a 200 cm:</p>
        <p style="text-align: center;">Diámetro = (10 cm × 200 cm) / 50 cm = 40 cm</p>
        """)
        aristarchus_info.setWordWrap(True)
        aristarchus_layout.addWidget(aristarchus_info)
        aristarchus_group.setLayout(aristarchus_layout)
        scroll_layout.addWidget(aristarchus_group)
        
        # Eratosthenes information
        eratosthenes_group = QGroupBox("Método de Eratóstenes")
        eratosthenes_layout = QVBoxLayout()
        
        eratosthenes_info = QLabel()
        eratosthenes_info.setText("""
        <h3>¿Cómo midió Eratóstenes la circunferencia de la Tierra?</h3>
        <p>Eratóstenes de Cirene (276-194 a.C.) midió la circunferencia de la Tierra con una precisión 
        sorprendente usando un método geométrico brillante. Aquí te explicamos cómo lo hizo:</p>
        
        <h3>El descubrimiento clave</h3>
        <p>Eratóstenes sabía que en Siena (hoy Asuán, Egipto), al mediodía del solsticio de verano, 
        los rayos del sol caían perpendicularmente y no proyectaban sombras en el fondo de un pozo profundo. 
        Sin embargo, en Alejandría, a unos 800 km al norte, los objetos verticales sí proyectaban sombras.</p>
        
        <h3>Los cálculos de Eratóstenes</h3>
        <p>1. <b>Medición del ángulo:</b> Eratóstenes midió el ángulo de la sombra proyectada por un 
        obelisco en Alejandría al mediodía del solsticio de verano. Encontró que era aproximadamente 7.2°.</p>
        
        <p>2. <b>Distancia entre ciudades:</b> La distancia entre Siena y Alejandría era de alrededor de 5000 estadios 
        (aproximadamente 800 km según las medidas de la época).</p>
        
        <p>3. <b>Proporción geométrica:</b> Eratóstenes razonó que si 7.2° correspondían a 800 km, 
        entonces los 360° de la circunferencia terrestre corresponderían a:</p>
        
        <p style="text-align: center;">Circunferencia = (360° / 7.2°) × 800 km = 50 × 800 km = 40,000 km</p>
        
        <p>¡Su cálculo de 40,000 km es muy cercano al valor actual de 40,075 km!</p>
        
        <h3>Adaptación para medir una pelota</h3>
        <p>Adaptamos este principio para medir el tamaño de una pelota:</p>
        <ol>
            <li>Pegar un palito verticalmente en la superficie de la pelota</li>
            <li>Iluminar la pelota con una linterna (simulando el Sol)</li>
            <li>Medir la longitud del palito y la longitud de su sombra</li>
            <li>Calcular el ángulo usando la función tangente: θ = arctan(sombra/palito)</li>
        </ol>
        
        <h3>Fórmula Principal</h3>
        <p>La relación trigonométrica es:</p>
        <p style="text-align: center;">tan(θ) = Longitud de la Sombra / Longitud del Palito</p>
        <p>Donde θ es el ángulo de incidencia de la luz.</p>
        
        <h3>Ejemplo de Cálculo</h3>
        <p>Si tenemos un palito de 5 cm que proyecta una sombra de 8.66 cm:</p>
        <p style="text-align: center;">θ = arctan(8.66 / 5) = arctan(1.732) ≈ 60°</p>
        
        <h3>Precisión histórica</h3>
        <p>El método de Eratóstenes fue revolucionario porque:</p>
        <ul>
            <li>Fue la primera medición científica del tamaño de la Tierra</li>
            <li>Demostró que la Tierra es esférica</li>
            <li>Tuvo un error de sólo about 1-2% respecto al valor actual</li>
            <li>Se basó en principios geométricos simples pero poderosos</li>
        </ul>
        """)
        eratosthenes_info.setWordWrap(True)
        eratosthenes_layout.addWidget(eratosthenes_info)
        eratosthenes_group.setLayout(eratosthenes_layout)
        scroll_layout.addWidget(eratosthenes_group)
        
        # Material information
        materials_group = QGroupBox("Materiales Requeridos")
        materials_layout = QVBoxLayout()
        
        materials_info = QLabel()
        materials_info.setText("""
        <ul>
            <li>Pelota de mínimo 40 cm de diámetro (inflable o de icopor)</li>
            <li>Círculo de cartón o cartulina de ∼10 cm de diámetro</li>
            <li>Palito de ∼5 cm de largo y adhesivo para fijarlo</li>
            <li>Linterna para simular la fuente de luz</li>
            <li>Cinta métrica para medir distancias</li>
        </ul>
        """)
        materials_layout.addWidget(materials_info)
        materials_group.setLayout(materials_layout)
        scroll_layout.addWidget(materials_group)
        
        scroll.setWidget(content)
        layout.addWidget(scroll)

