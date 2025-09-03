import sys
import numpy as np
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QGroupBox, QLabel, QSlider, QDoubleSpinBox,
                               QTabWidget, QPushButton, QSizePolicy, QTextEdit, 
                               QFrame, QScrollArea, QGridLayout, QLineEdit)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

# Import matplotlib con solución de compatibilidad para PySide6
import matplotlib
matplotlib.use('QtAgg')
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt


class SphericalComparisonTab(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        main_layout = QHBoxLayout(self)
        
        # Panel izquierdo para controles
        left_panel = QWidget()
        left_panel.setMaximumWidth(350)
        left_layout = QVBoxLayout(left_panel)
        
        # Entrada para primera coordenada
        coord1_group = QGroupBox("Primera Coordenada")
        coord1_layout = QGridLayout(coord1_group)
        
        coord1_layout.addWidget(QLabel("Latitud (G°M'S\")"), 0, 0)
        self.lat1_input = QLineEdit("37°48'33\"")
        self.lat1_input.textChanged.connect(self.calculate_distance)
        coord1_layout.addWidget(self.lat1_input, 0, 1)
        
        coord1_layout.addWidget(QLabel("Longitud (G°M'S\")"), 1, 0)
        self.lon1_input = QLineEdit("122°25'42\"")
        self.lon1_input.textChanged.connect(self.calculate_distance)
        coord1_layout.addWidget(self.lon1_input, 1, 1)
        
        coord1_layout.addWidget(QLabel("Altitud (m)"), 2, 0)
        self.alt1_input = QDoubleSpinBox()
        self.alt1_input.setRange(0, 10000)
        self.alt1_input.setValue(100)
        self.alt1_input.valueChanged.connect(self.calculate_distance)
        coord1_layout.addWidget(self.alt1_input, 2, 1)
        
        left_layout.addWidget(coord1_group)
        
        # Entrada para segunda coordenada
        coord2_group = QGroupBox("Segunda Coordenada")
        coord2_layout = QGridLayout(coord2_group)
        
        coord2_layout.addWidget(QLabel("Latitud (G°M'S\")"), 0, 0)
        self.lat2_input = QLineEdit("40°42'51\"")
        self.lat2_input.textChanged.connect(self.calculate_distance)
        coord2_layout.addWidget(self.lat2_input, 0, 1)
        
        coord2_layout.addWidget(QLabel("Longitud (G°M'S\")"), 1, 0)
        self.lon2_input = QLineEdit("74°0'47\"")
        self.lon2_input.textChanged.connect(self.calculate_distance)
        coord2_layout.addWidget(self.lon2_input, 1, 1)
        
        coord2_layout.addWidget(QLabel("Altitud (m)"), 2, 0)
        self.alt2_input = QDoubleSpinBox()
        self.alt2_input.setRange(0, 10000)
        self.alt2_input.setValue(50)
        self.alt2_input.valueChanged.connect(self.calculate_distance)
        coord2_layout.addWidget(self.alt2_input, 2, 1)
        
        left_layout.addWidget(coord2_group)
        
        # Información de cálculo
        calc_group = QGroupBox("Cálculos")
        calc_layout = QVBoxLayout(calc_group)
        
        self.distance_label = QLabel("Distancia: Calculando...")
        calc_layout.addWidget(self.distance_label)
        
        self.altitude_diff_label = QLabel("Diferencia de altitud: Calculando...")
        calc_layout.addWidget(self.altitude_diff_label)
        
        self.angle_label = QLabel("Ángulo entre puntos: Calculando...")
        calc_layout.addWidget(self.angle_label)
        
        left_layout.addWidget(calc_group)
        
        # Opciones de visualización
        options_group = QGroupBox("Opciones de Visualización")
        options_layout = QVBoxLayout(options_group)
        
        self.show_earth = QPushButton("Alternar Visibilidad de la Tierra")
        self.show_earth.setCheckable(True)
        self.show_earth.setChecked(True)
        options_layout.addWidget(self.show_earth)
        
        self.show_grid = QPushButton("Alternar Cuadrícula")
        self.show_grid.setCheckable(True)
        self.show_grid.setChecked(True)
        options_layout.addWidget(self.show_grid)
        
        self.show_labels = QPushButton("Alternar Etiquetas")
        self.show_labels.setCheckable(True)
        self.show_labels.setChecked(True)
        options_layout.addWidget(self.show_labels)
        
        left_layout.addWidget(options_group)
        
        # Botón de actualización
        self.update_button = QPushButton("Actualizar Visualización")
        left_layout.addWidget(self.update_button)
        
        left_layout.addStretch()
        
        main_layout.addWidget(left_panel)
        
        # Panel derecho para visualización
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        
        # Figura de matplotlib
        self.figure = Figure(figsize=(10, 8), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        right_layout.addWidget(self.canvas)
        
        main_layout.addWidget(right_panel, 1)
        
        # Conectar señales
        self.update_button.clicked.connect(self.update_visualization)
        self.show_earth.clicked.connect(self.update_visualization)
        self.show_grid.clicked.connect(self.update_visualization)
        self.show_labels.clicked.connect(self.update_visualization)
        
        # Visualización inicial
        self.update_visualization()
        self.calculate_distance()
    
    def dms_to_decimal(self, dms_str):
        """Convertir cadena grados-minutos-segundos a grados decimales"""
        try:
            # Limpiar la cadena y reemplazar caracteres especiales
            clean_str = dms_str.replace('°', ' ').replace("'", ' ').replace('"', ' ').replace('  ', ' ')
            parts = clean_str.split()
            
            # Manejar signo negativo si está presente
            sign = 1
            if parts[0].startswith('-'):
                sign = -1
                parts[0] = parts[0][1:]
            
            degrees = float(parts[0]) if parts else 0
            minutes = float(parts[1]) if len(parts) > 1 else 0
            seconds = float(parts[2]) if len(parts) > 2 else 0
            
            decimal_degrees = sign * (degrees + minutes/60 + seconds/3600)
            return decimal_degrees
        except:
            return 0.0
    
    def calculate_distance(self):
        """Calcular la distancia entre los dos puntos"""
        try:
            # Obtener coordenadas
            lat1 = self.dms_to_decimal(self.lat1_input.text())
            lon1 = self.dms_to_decimal(self.lon1_input.text())
            alt1 = self.alt1_input.value()
            
            lat2 = self.dms_to_decimal(self.lat2_input.text())
            lon2 = self.dms_to_decimal(self.lon2_input.text())
            alt2 = self.alt2_input.value()
            
            # Radio de la Tierra en metros
            R = 6371000  # metros
            
            # Convertir a radianes
            lat1_rad = np.radians(lat1)
            lon1_rad = np.radians(lon1)
            lat2_rad = np.radians(lat2)
            lon2_rad = np.radians(lon2)
            
            # Diferencia de coordenadas
            dlat = lat2_rad - lat1_rad
            dlon = lon2_rad - lon1_rad
            
            # Fórmula de Haversine para distancia en superficie
            a = np.sin(dlat/2)**2 + np.cos(lat1_rad) * np.cos(lat2_rad) * np.sin(dlon/2)**2
            c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1-a))
            surface_distance = R * c
            
            # Diferencia de altitud
            altitude_diff = abs(alt2 - alt1)
            
            # Distancia en línea recta (3D)
            straight_distance = np.sqrt(surface_distance**2 + altitude_diff**2)
            
            # Ángulo entre los puntos desde el centro de la Tierra
            # Producto punto de vectores
            x1 = np.cos(lat1_rad) * np.cos(lon1_rad)
            y1 = np.cos(lat1_rad) * np.sin(lon1_rad)
            z1 = np.sin(lat1_rad)
            
            x2 = np.cos(lat2_rad) * np.cos(lon2_rad)
            y2 = np.cos(lat2_rad) * np.sin(lon2_rad)
            z2 = np.sin(lat2_rad)
            
            dot_product = x1*x2 + y1*y2 + z1*z2
            angle_rad = np.arccos(np.clip(dot_product, -1.0, 1.0))
            angle_deg = np.degrees(angle_rad)
            
            # Actualizar etiquetas
            self.distance_label.setText(f"Distancia: {straight_distance/1000:.2f} km ({straight_distance:.0f} m)")
            self.altitude_diff_label.setText(f"Diferencia de altitud: {altitude_diff:.2f} m")
            self.angle_label.setText(f"Ángulo entre puntos: {angle_deg:.2f}°")
            
        except Exception as e:
            self.distance_label.setText("Distancia: Error en cálculo")
            self.altitude_diff_label.setText("Diferencia de altitud: Error en cálculo")
            self.angle_label.setText("Ángulo entre puntos: Error en cálculo")
    
    def update_visualization(self):
        self.figure.clear()
        
        # Obtener coordenadas
        lat1 = self.dms_to_decimal(self.lat1_input.text())
        lon1 = self.dms_to_decimal(self.lon1_input.text())
        alt1 = self.alt1_input.value()
        
        lat2 = self.dms_to_decimal(self.lat2_input.text())
        lon2 = self.dms_to_decimal(self.lon2_input.text())
        alt2 = self.alt2_input.value()
        
        # Crear gráfico 3D
        ax = self.figure.add_subplot(111, projection='3d')
        
        # Parámetros de la Tierra
        earth_radius = 6371  # km
        
        # Convertir a radianes
        lat1_rad = np.radians(lat1)
        lon1_rad = np.radians(lon1)
        lat2_rad = np.radians(lat2)
        lon2_rad = np.radians(lon2)
        
        # Convertir altitudes a km y escalar para visualización
        alt1_km = alt1 / 1000
        alt2_km = alt2 / 1000
        scale_factor = 1.0  # Factor de escala para mejor visualización
        
        # Calcular posiciones
        r1 = (earth_radius + alt1_km * scale_factor)
        x1 = r1 * np.cos(lat1_rad) * np.cos(lon1_rad)
        y1 = r1 * np.cos(lat1_rad) * np.sin(lon1_rad)
        z1 = r1 * np.sin(lat1_rad)
        
        r2 = (earth_radius + alt2_km * scale_factor)
        x2 = r2 * np.cos(lat2_rad) * np.cos(lon2_rad)
        y2 = r2 * np.cos(lat2_rad) * np.sin(lon2_rad)
        z2 = r2 * np.sin(lat2_rad)
        
        # Dibujar Tierra
        if self.show_earth.isChecked():
            u = np.linspace(0, 2 * np.pi, 100)
            v = np.linspace(0, np.pi, 100)
            x = earth_radius * np.outer(np.cos(u), np.sin(v))
            y = earth_radius * np.outer(np.sin(u), np.sin(v))
            z = earth_radius * np.outer(np.ones(np.size(u)), np.cos(v))
            ax.plot_surface(x, y, z, color='lightblue', alpha=0.3)
        
        # Dibujar puntos
        ax.scatter([x1], [y1], [z1], color='red', s=100, label=f'Punto 1: {alt1}m')
        ax.scatter([x2], [y2], [z2], color='green', s=100, label=f'Punto 2: {alt2}m')
        
        # Dibujar líneas desde el centro a los puntos
        ax.plot([0, x1], [0, y1], [0, z1], 'r--', alpha=0.5)
        ax.plot([0, x2], [0, y2], [0, z2], 'g--', alpha=0.5)
        
        # Dibujar línea entre puntos
        ax.plot([x1, x2], [y1, y2], [z1, z2], 'b-', linewidth=2, label='Distancia')
        
        # Añadir etiquetas
        if self.show_labels.isChecked():
            lat1_str = f"{abs(lat1):.2f}°{'N' if lat1 >= 0 else 'S'}"
            lon1_str = f"{abs(lon1):.2f}°{'E' if lon1 >= 0 else 'W'}"
            lat2_str = f"{abs(lat2):.2f}°{'N' if lat2 >= 0 else 'S'}"
            lon2_str = f"{abs(lon2):.2f}°{'E' if lon2 >= 0 else 'W'}"
            
            ax.text(x1, y1, z1, f'  ({lat1_str}, {lon1_str}, {alt1}m)', color='red')
            ax.text(x2, y2, z2, f'  ({lat2_str}, {lon2_str}, {alt2}m)', color='green')
        
        # Establecer etiquetas y título
        ax.set_xlabel('X (km)')
        ax.set_ylabel('Y (km)')
        ax.set_zlabel('Z (km)')
        ax.set_title('Comparación de Coordenadas Esféricas')
        
        # Establecer relación de aspecto
        ax.set_box_aspect([1, 1, 1])
        
        # Añadir cuadrícula
        ax.grid(self.show_grid.isChecked())
        
        # Añadir leyenda
        ax.legend()
        
        self.canvas.draw()


class AboutTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        scroll_layout = QVBoxLayout(content)
        
        # Información del desarrollador
        dev_group = QGroupBox("Información del Desarrollador")
        dev_layout = QVBoxLayout()
        
        dev_info = QLabel()
        dev_info.setText("""""")
        dev_info.setWordWrap(True)
        dev_info.setOpenExternalLinks(True)
        dev_layout.addWidget(dev_info)
        dev_group.setLayout(dev_layout)
        scroll_layout.addWidget(dev_group)
        
        scroll.setWidget(content)
        layout.addWidget(scroll)