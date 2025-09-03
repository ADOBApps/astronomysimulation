from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QGroupBox, QLabel, QSlider, QDoubleSpinBox,
                               QTabWidget, QPushButton, QSizePolicy, QTextEdit, 
                               QFrame, QScrollArea, QGridLayout)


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
        <p><b>Date:</b> 02/09/2025</p>
        <p><b>Contact:</b> acxel.orozco@correounivalle.edu.co.com</p>
        <p><b>GitHub:</b> <a href="https://github.com/ADOBApps">github.com/ADOBApps</a></p>
        <hr>
        <h3>Tecnologías Utilizadas</h3>
        <ul>
            <li>Python 3.x</li>
            <li>PySide6 para la interfaz gráfica</li>
            <li>Matplotlib para visualizaciones 2D y 3D</li>
            <li>NumPy para cálculos matemáticos</li>
        </ul>
                         
        <h3>Características de la Comparación Esférica</h3>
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
        
        <p style="font-style: italic;">Desarrollado con fines educativos - Septiembre 2025</p>
        <hr>

        <h3>Simulación de Medición de Pelota</h3>
        <p>Esta aplicación fue desarrollada para ayudar a los estudiantes a comprender los principios 
        geométricos detrás de dos métodos históricos para medir objetos esféricos.</p>
        <h3>Características de los método de Aristarco y de Eratóstenes</h3>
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
