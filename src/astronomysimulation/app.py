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

from views.tabs.infotab import InfoTab
from views.tabs.sizeexplanationtab import SizeExplanationTab
from views.tabs.abouttab import AboutTab
from views.tabs.sphericalcomparison import SphericalComparisonTab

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

        # Add Spherical Comparison tab
        self.visualization_tab = SphericalComparisonTab()
        self.tabs.addTab(self.visualization_tab, "Comparación Esférica")
        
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

        # Aplicar estilos
        self.apply_styles()
        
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

    
    def apply_styles(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f0f0;
            }
            QTabWidget::pane {
                border: 1px solid #cccccc;
                background: white;
            }
            QTabBar::tab {
                background: #e0e0e0;
                border: 1px solid #cccccc;
                padding: 8px;
                margin-right: 2px;
                border-top-left-radius: 4px;
                border-top-right-radius: 4px;
            }
            QTabBar::tab:selected {
                background: white;
                border-bottom: 2px solid #0078d7;
            }
            QGroupBox {
                font-weight: bold;
                border: 1px solid #cccccc;
                border-radius: 5px;
                margin-top: 1ex;
                padding-top: 10px;
                background: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QPushButton {
                background-color: #0078d7;
                color: white;
                border: none;
                padding: 8px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
            QPushButton:checked {
                background-color: #005a9e;
            }
            QLabel {
                padding: 2px;
            }
        """)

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