from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QGroupBox, QLabel, QSlider, QDoubleSpinBox,
                               QTabWidget, QPushButton, QSizePolicy, QTextEdit, 
                               QFrame, QScrollArea, QGridLayout)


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
