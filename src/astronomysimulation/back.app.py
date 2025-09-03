import sys
import numpy as np
import math
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QGroupBox, QLabel, QSlider, QDoubleSpinBox,
                               QTabWidget, QPushButton, QSizePolicy, QTextEdit, 
                               QFrame, QScrollArea, QGridLayout)
from PySide6.QtCore import Qt, QRect
from PySide6.QtGui import QScreen
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from matplotlib.patches import Circle, Arc
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

class SphereVisualization(FigureCanvas):
    def __init__(self, width=5, height=4, dpi=100):
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        super().__init__(self.fig)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
    def plot_aristarchus(self, ball_diameter, circle_diameter, distance_to_circle, distance_to_ball, actual_diameter):
        self.fig.clear()
        
        # Calculate the apparent size
        apparent_angle = 2 * math.atan((circle_diameter/2) / distance_to_circle)
        calculated_diameter = (circle_diameter * distance_to_ball) / distance_to_circle
        
        # Calculate error percentage
        error_percentage = 0
        if actual_diameter > 0:
            error_percentage = abs((calculated_diameter - actual_diameter) / actual_diameter) * 100
        
        # Create a 2D visualization
        ax = self.fig.add_subplot(111)
        
        # Draw observer
        ax.plot(0, 0, 'ko', markersize=8, label='Observador')
        
        # Draw lines of sight to the circle
        circle_angle = apparent_angle / 2
        circle_x = distance_to_circle
        circle_y_top = circle_diameter/2
        circle_y_bottom = -circle_diameter/2
        
        ax.plot([0, circle_x], [0, circle_y_top], 'r--', alpha=0.7)
        ax.plot([0, circle_x], [0, circle_y_bottom], 'r--', alpha=0.7)
        
        # Draw the circle
        circle = Circle((circle_x, 0), circle_diameter/2, fill=False, color='blue', linewidth=2)
        ax.add_patch(circle)
        ax.text(circle_x, circle_diameter/2 + 0.5, f'Círculo\n⌀{circle_diameter} cm', 
                ha='center', va='bottom')
        
        # Draw lines of sight to the ball
        ball_x = distance_to_ball
        ball_y_top = (ball_diameter/2)
        ball_y_bottom = -(ball_diameter/2)
        
        ax.plot([0, ball_x], [0, ball_y_top], 'g--', alpha=0.7)
        ax.plot([0, ball_x], [0, ball_y_bottom], 'g--', alpha=0.7)
        
        # Draw the ball
        ball = Circle((ball_x, 0), ball_diameter/2, fill=False, color='orange', linewidth=2)
        ax.add_patch(ball)
        ax.text(ball_x, ball_diameter/2 + 0.5, f'Pelota\n⌀{ball_diameter:.1f} cm', 
                ha='center', va='bottom')
        
        # Set labels and limits
        ax.set_xlabel('Distancia (cm)')
        ax.set_ylabel('Altura (cm)')
        ax.set_title(f'Método de Aristarco\nÁngulo aparente: {math.degrees(apparent_angle):.2f}°\n'
                     f'Diámetro calculado: {calculated_diameter:.1f} cm\n'
                     f'Error: {error_percentage:.1f}%')
        ax.grid(True)
        ax.legend()
        ax.set_xlim(-5, max(distance_to_ball, distance_to_circle) + 10)
        ax.set_ylim(-max(ball_diameter, circle_diameter)*1.2, max(ball_diameter, circle_diameter)*1.2)
        ax.set_aspect('equal')
        
        self.draw()
        
    def plot_eratosthenes(self, ball_diameter, stick_length, shadow_length, distance_to_light):
        self.fig.clear()
        
        # Create a 2D visualization for better understanding
        ax = self.fig.add_subplot(111)
        
        # Calculate the angle
        angle_rad = math.atan(shadow_length / stick_length)
        angle_deg = math.degrees(angle_rad)
        
        # Position the stick
        stick_x = ball_diameter/2
        stick_base_y = 0
        stick_top_y = stick_length
        
        # Draw the stick
        ax.plot([stick_x, stick_x], [stick_base_y, stick_top_y], 'b-', linewidth=3, label='Palito')
        
        # Draw the shadow
        shadow_end_x = stick_x + shadow_length
        ax.plot([stick_x, shadow_end_x], [stick_base_y, stick_base_y], 'k-', linewidth=2, label='Sombra')
        
        # Draw the light rays
        light_x = stick_x + distance_to_light
        light_y = 100  # High position for light source
        
        # Draw light ray to top of stick
        ax.plot([light_x, stick_x], [light_y, stick_top_y], 'y--', alpha=0.7, label='Rayo de luz')
        
        # Draw light ray to end of shadow
        ax.plot([light_x, shadow_end_x], [light_y, stick_base_y], 'y--', alpha=0.7)
        
        # Draw the ball
        ball = Circle((ball_diameter/2, 0), ball_diameter/2, fill=False, color='orange', linewidth=2)
        ax.add_patch(ball)
        ax.text(ball_diameter/2, ball_diameter/2 + 2, f'Pelota\n⌀{ball_diameter:.1f} cm', 
                ha='center', va='bottom')
        
        # Draw angle arc
        arc = Arc((stick_x, stick_base_y), 10, 10, theta1=0, theta2=angle_deg, color='red')
        ax.add_patch(arc)
        ax.text(stick_x + 5, 3, f'{angle_deg:.1f}°', color='red', fontsize=12)
        
        # Draw light source
        ax.plot(light_x, light_y, 'yo', markersize=10, label='Linterna')
        
        # Set labels and title
        ax.set_xlabel('Distancia (cm)')
        ax.set_ylabel('Altura (cm)')
        ax.set_title(f'Método de Eratóstenes Adaptado\nÁngulo de sombra: {angle_deg:.1f}°\n'
                     f'Relación sombra/palito: {shadow_length/stick_length:.2f}')
        ax.grid(True)
        ax.legend()
        ax.set_xlim(-10, max(ball_diameter, light_x) + 20)
        ax.set_ylim(-10, light_y + 10)
        ax.set_aspect('equal')
        
        self.draw()

class InfoTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        scroll_layout = QVBoxLayout(content)
        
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
        
        <p>2. <b>Distancia entre ciudades:</b> La distancia entre Siena y Alejandría era de about 5000 estadios 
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

class SizeExplanationTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        scroll_layout = QVBoxLayout(content)
        
        # Size explanation
        size_group = QGroupBox("¿Por qué la pelota debe ser grande?")
        size_layout = QVBoxLayout()
        
        size_info = QLabel()
        size_info.setText("""
        <h3>Importancia del tamaño de la pelota</h3>
        <p>La recomendación de usar una pelota de al menos 40 cm de diámetro se basa en principios geométricos 
        y de precisión en la medición. Aquí te explicamos las razones:</p>
        
        <h3>1. Reducción del error porcentual</h3>
        <p>El error relativo en mediciones angulares es inversamente proporcional al tamaño del objeto:</p>
        <ul>
            <li>Con objetos pequeños, pequeños errores de medición resultan en grandes errores porcentuales</li>
            <li>Con objetos grandes, los mismos errores de medición tienen menor impacto</li>
        </ul>
        
        <p><b>Ejemplo:</b></p>
        <ul>
            <li>Si mides mal por 1 cm una distancia de 50 cm: error del 2%</li>
            <li>Si mides mal por 1 cm una distancia de 200 cm: error del 0.5%</li>
        </ul>
        
        <h3>2. Limitaciones de la visión humana</h3>
        <p>El ojo humano tiene una resolución angular limitada (aproximadamente 1 minuto de arco o 0.0167° 
        para la visión normal). Para objetos pequeños:</p>
        <ul>
            <li>Es difícil alinear perfectamente el círculo de referencia con los bordes de la pelota</li>
            <li>Pequeñas desviaciones en la alineación causan grandes errores en el cálculo</li>
        </ul>
        
        <h3>3. Relación distancia-tamaño</h3>
        <p>Para que el método de Aristarco funcione correctamente:</p>
        <ul>
            <li>Debes mantener una distancia razonable para observar toda la pelota</li>
            <li>Con pelotas pequeñas, necesitas acercarte mucho, lo que amplifica los errores de paralaje</li>
            <li>Con pelotas grandes, puedes mantener distancias de observación más cómodas y precisas</li>
        </ul>
        
        <h3>4. Simulación del método de Eratóstenes</h3>
        <p>Para el método adaptado de Eratóstenes:</p>
        <ul>
            <li>Necesitas espacio suficiente para pegar el palito y medir la sombra</li>
            <li>En una pelota pequeña, el palito sería demasiado pequeño en proporción</li>
            <li>La curvatura de una pelota pequeña distorsiona más la medición de la sombra</li>
        </ul>
        
        <h3>5. Demostración pedagógica</h3>
        <p>Desde una perspectiva educativa:</p>
        <ul>
            <li>Los estudiantes comprenden mejor los conceptos con objetos de tamaño visible</li>
            <li>Es más fácil visualizar los principios geométricos con objetos grandes</li>
            <li>Los resultados son más impactantes y memorables</li>
        </ul>
        
        <h3>¿Qué pasa si uso una pelota más pequeña?</h3>
        <p>Puedes intentarlo, pero ten en cuenta que:</p>
        <ul>
            <li>Los errores de medición serán más significativos</li>
            <li>Necesitarás instrumentos de medición más precisos</li>
            <li>La alineación visual será más challenging</li>
            <li>Los resultados pueden tener variaciones mayores al 10-15%</li>
        </ul>
        
        <h3>Conclusión</h3>
        <p>Los 40 cm son una recomendación basada en el equilibrio entre:</p>
        <ul>
            <li>Precisión aceptable (error < 5%)</li>
            <li>Facilidad de implementación</li>
            <li>Claridad visual para fines educativos</li>
            <li>Disponibilidad de materiales (pelotas de este tamaño son comunes)</li>
        </ul>
        
        <p>Si no tienes una pelota de 40 cm, puedes intentar con una más pequeña, pero sé consciente 
        de que los resultados pueden tener mayor margen de error y asegúrate de realizar mediciones 
        extremadamente cuidadosas.</p>
        """)
        size_info.setWordWrap(True)
        size_layout.addWidget(size_info)
        size_group.setLayout(size_layout)
        scroll_layout.addWidget(size_group)
        
        scroll.setWidget(content)
        layout.addWidget(scroll)

class AboutTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        scroll_layout = QVBoxLayout(content)
        
        # Developer information
        dev_group = QGroupBox("Información del Desarrollador")
        dev_layout = QVBoxLayout()
        
        dev_info = QLabel()
        dev_info.setText("""
        <p><b>Developer:</b> Acxel David Orozco Baldomero</p>
        <p><b>Date:</b> 30/08/2025</p>
        <p><b>Contact:</b> acxel.orozco@correounivalle.edu.co.com</p>
        <p><b>GitHub:</b> <a href="https://github.com/ADOBApps">github.com/ADOBApps</a></p>
        <h3>Simulación de Medición de Pelota</h3>
        <p>Esta aplicación fue desarrollada para ayudar a los estudiantes a comprender los principios 
        geométricos detrás de dos métodos históricos para medir objetos esféricos.</p>
        
        <h3>Tecnologías Utilizadas</h3>
        <ul>
            <li>Python 3.x</li>
            <li>PySide6 para la interfaz gráfica</li>
            <li>Matplotlib para visualizaciones 2D y 3D</li>
            <li>NumPy para cálculos matemáticos</li>
        </ul>
        
        <h3>Características de la Aplicación</h3>
        <ul>
            <li>Simulación interactiva del método de Aristarco</li>
            <li>Visualización 3D del método de Eratóstenes</li>
            <li>Controles ajustables para todos los parámetros</li>
            <li>Información educativa sobre ambos métodos</li>
            <li>Compatible con Briefcase para empaquetado en Windows</li>
        </ul>
        
        <h3>Instrucciones de Uso</h3>
        <ol>
            <li>Selecciona la pestaña del método que deseas explorar</li>
            <li>Ajusta los parámetros usando los controles deslizantes</li>
            <li>Observa cómo cambia la visualización en tiempo real</li>
            <li>Consulta la pestaña de Información para entender los principios</li>
        </ol>
        
        <h3>Para Educadores</h3>
        <p>Esta herramienta es ideal para clases de física, matemáticas o historia de la ciencia. 
        Permite a los estudiantes visualizar conceptos abstractos y comprender cómo los antiguos 
        científicos realizaban mediciones sin tecnología moderna.</p>
        
        <p style="font-style: italic;">Desarrollado con fines educativos - Septiembre 2025</p>
        """)
        dev_info.setWordWrap(True)
        dev_layout.addWidget(dev_info)
        dev_group.setLayout(dev_layout)
        scroll_layout.addWidget(dev_group)
        
        scroll.setWidget(content)
        layout.addWidget(scroll)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simulación de Medición de Pelota")
        
        # Obtener la geometría de la pantalla principal
        primary_screen = QApplication.primaryScreen()
        screen_geometry = primary_screen.availableGeometry()
        
        # Calcular tamaño de ventana como porcentaje de la pantalla (80% en este caso)
        width = int(screen_geometry.width() * 0.8)
        height = int(screen_geometry.height() * 0.8)
        
        # Establecer el tamaño de la ventana
        self.setGeometry(
            (screen_geometry.width() - width) // 2,  # Centrar horizontalmente
            (screen_geometry.height() - height) // 2, # Centrar verticalmente
            width, height
        )
        
        # Establecer tamaño mínimo para evitar ventana demasiado pequeña
        self.setMinimumSize(int(width * 0.5), int(height * 0.5))
        
        # Central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Create tab widget
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        
        # Create Aristarchus tab
        aristarchus_tab = QWidget()
        aristarchus_layout = QVBoxLayout(aristarchus_tab)
        
        # Aristarchus controls
        aristarchus_group = QGroupBox("Parámetros del Método de Aristarco")
        aristarchus_controls_layout = QHBoxLayout()
        
        # Circle diameter control
        circle_diameter_layout = QVBoxLayout()
        circle_diameter_layout.addWidget(QLabel("Diámetro del círculo (cm):"))
        self.circle_diameter_spin = QDoubleSpinBox()
        self.circle_diameter_spin.setRange(1, 20)
        self.circle_diameter_spin.setValue(10)
        self.circle_diameter_spin.setSingleStep(0.5)
        circle_diameter_layout.addWidget(self.circle_diameter_spin)
        aristarchus_controls_layout.addLayout(circle_diameter_layout)
        
        # Distance to circle control
        distance_circle_layout = QVBoxLayout()
        distance_circle_layout.addWidget(QLabel("Distancia al círculo (cm):"))
        self.distance_circle_spin = QDoubleSpinBox()
        self.distance_circle_spin.setRange(10, 200)
        self.distance_circle_spin.setValue(50)
        self.distance_circle_spin.setSingleStep(1)
        distance_circle_layout.addWidget(self.distance_circle_spin)
        aristarchus_controls_layout.addLayout(distance_circle_layout)
        
        # Distance to ball control
        distance_ball_layout = QVBoxLayout()
        distance_ball_layout.addWidget(QLabel("Distancia a la pelota (cm):"))
        self.distance_ball_spin = QDoubleSpinBox()
        self.distance_ball_spin.setRange(50, 500)
        self.distance_ball_spin.setValue(200)
        self.distance_ball_spin.setSingleStep(5)
        distance_ball_layout.addWidget(self.distance_ball_spin)
        aristarchus_controls_layout.addLayout(distance_ball_layout)
        
        # Actual ball diameter (for simulation)
        actual_diameter_layout = QVBoxLayout()
        actual_diameter_layout.addWidget(QLabel("Diámetro real de la pelota (cm):"))
        self.actual_diameter_spin = QDoubleSpinBox()
        self.actual_diameter_spin.setRange(10, 100)
        self.actual_diameter_spin.setValue(40)
        self.actual_diameter_spin.setSingleStep(1)
        actual_diameter_layout.addWidget(self.actual_diameter_spin)
        aristarchus_controls_layout.addLayout(actual_diameter_layout)
        
        aristarchus_group.setLayout(aristarchus_controls_layout)
        aristarchus_layout.addWidget(aristarchus_group)
        
        # Aristarchus visualization - AHORA RESPONSIVA
        self.aristarchus_viz = SphereVisualization(width=6, height=4, dpi=100)
        self.aristarchus_viz.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        aristarchus_layout.addWidget(self.aristarchus_viz, 1)  # El 1 hace que expanda
        
        # Add Aristarchus tab to tabs
        self.tabs.addTab(aristarchus_tab, "Método de Aristarco")
        
        # Create Eratosthenes tab
        eratosthenes_tab = QWidget()
        eratosthenes_layout = QVBoxLayout(eratosthenes_tab)
        
        # Eratosthenes controls
        eratosthenes_group = QGroupBox("Parámetros del Método de Eratóstenes")
        eratosthenes_controls_layout = QHBoxLayout()
        
        # Stick length control
        stick_length_layout = QVBoxLayout()
        stick_length_layout.addWidget(QLabel("Longitud del palito (cm):"))
        self.stick_length_spin = QDoubleSpinBox()
        self.stick_length_spin.setRange(1, 20)
        self.stick_length_spin.setValue(5)
        self.stick_length_spin.setSingleStep(0.5)
        stick_length_layout.addWidget(self.stick_length_spin)
        eratosthenes_controls_layout.addLayout(stick_length_layout)
        
        # Shadow length control
        shadow_length_layout = QVBoxLayout()
        shadow_length_layout.addWidget(QLabel("Longitud de la sombra (cm):"))
        self.shadow_length_spin = QDoubleSpinBox()
        self.shadow_length_spin.setRange(0, 50)
        self.shadow_length_spin.setValue(8.66)  # For 60 degree angle with 5cm stick
        self.shadow_length_spin.setSingleStep(0.5)
        shadow_length_layout.addWidget(self.shadow_length_spin)
        eratosthenes_controls_layout.addLayout(shadow_length_layout)
        
        # Distance to light control
        distance_light_layout = QVBoxLayout()
        distance_light_layout.addWidget(QLabel("Distancia a la linterna (cm):"))
        self.distance_light_spin = QDoubleSpinBox()
        self.distance_light_spin.setRange(10, 200)
        self.distance_light_spin.setValue(100)
        self.distance_light_spin.setSingleStep(5)
        distance_light_layout.addWidget(self.distance_light_spin)
        eratosthenes_controls_layout.addLayout(distance_light_layout)
        
        # Ball diameter control for Eratosthenes
        ball_diameter_eratosthenes_layout = QVBoxLayout()
        ball_diameter_eratosthenes_layout.addWidget(QLabel("Diámetro de la pelota (cm):"))
        self.ball_diameter_eratosthenes_spin = QDoubleSpinBox()
        self.ball_diameter_eratosthenes_spin.setRange(10, 100)
        self.ball_diameter_eratosthenes_spin.setValue(40)
        self.ball_diameter_eratosthenes_spin.setSingleStep(1)
        ball_diameter_eratosthenes_layout.addWidget(self.ball_diameter_eratosthenes_spin)
        eratosthenes_controls_layout.addLayout(ball_diameter_eratosthenes_layout)
        
        eratosthenes_group.setLayout(eratosthenes_controls_layout)
        eratosthenes_layout.addWidget(eratosthenes_group)
        
        # Eratosthenes visualization - AHORA RESPONSIVA
        self.eratosthenes_viz = SphereVisualization(width=6, height=4, dpi=100)
        self.eratosthenes_viz.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        eratosthenes_layout.addWidget(self.eratosthenes_viz, 1)  # El 1 hace que expanda
        
        # Add Eratosthenes tab to tabs
        self.tabs.addTab(eratosthenes_tab, "Método de Eratóstenes")
        
        # Add Info tab
        info_tab = InfoTab()
        self.tabs.addTab(info_tab, "Información/Cálculos")
        
        # Add Size Explanation tab
        size_tab = SizeExplanationTab()
        self.tabs.addTab(size_tab, "¿Por qué 40 cm?")
        
        # Add About tab
        about_tab = AboutTab()
        self.tabs.addTab(about_tab, "Acerca del Desarrollador")
        
        # Connect signals
        self.circle_diameter_spin.valueChanged.connect(self.update_aristarchus)
        self.distance_circle_spin.valueChanged.connect(self.update_aristarchus)
        self.distance_ball_spin.valueChanged.connect(self.update_aristarchus)
        self.actual_diameter_spin.valueChanged.connect(self.update_aristarchus)
        
        self.stick_length_spin.valueChanged.connect(self.update_eratosthenes)
        self.shadow_length_spin.valueChanged.connect(self.update_eratosthenes)
        self.distance_light_spin.valueChanged.connect(self.update_eratosthenes)
        self.ball_diameter_eratosthenes_spin.valueChanged.connect(self.update_eratosthenes)
        
        # Initial update
        self.update_aristarchus()
        self.update_eratosthenes()
        
    def resizeEvent(self, event):
        """Maneja el redimensionamiento de la ventana"""
        super().resizeEvent(event)
        # Actualizar visualizaciones cuando cambia el tamaño
        self.update_aristarchus()
        self.update_eratosthenes()
        
    def update_aristarchus(self):
        circle_diameter = self.circle_diameter_spin.value()
        distance_to_circle = self.distance_circle_spin.value()
        distance_to_ball = self.distance_ball_spin.value()
        actual_diameter = self.actual_diameter_spin.value()
        
        self.aristarchus_viz.plot_aristarchus(
            actual_diameter, circle_diameter, distance_to_circle, distance_to_ball, actual_diameter
        )
    
    def update_eratosthenes(self):
        stick_length = self.stick_length_spin.value()
        shadow_length = self.shadow_length_spin.value()
        distance_to_light = self.distance_light_spin.value()
        ball_diameter = self.ball_diameter_eratosthenes_spin.value()
        
        self.eratosthenes_viz.plot_eratosthenes(
            ball_diameter, stick_length, shadow_length, distance_to_light
        )

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())