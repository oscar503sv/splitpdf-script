# Guía de Contribución

¡Gracias por tu interés en contribuir a Split PDF! 🎉

## 🚀 Cómo Contribuir

### Reportar Bugs

Si encuentras un bug, por favor crea un issue con la siguiente información:

1. **Descripción del problema**: Explica claramente qué salió mal
2. **Pasos para reproducir**: Lista los pasos exactos para recrear el problema
3. **Comportamiento esperado**: Describe qué esperabas que pasara
4. **Capturas de pantalla**: Si aplica, agrega capturas de pantalla
5. **Información del sistema**:
   - Versión de Python
   - Sistema operativo
   - Versión de PyPDF2

### Sugerir Mejoras

Para sugerir nuevas características:

1. Crea un issue con la etiqueta "enhancement"
2. Describe la característica en detalle
3. Explica por qué sería útil
4. Proporciona ejemplos de uso

### Pull Requests

1. **Fork** el repositorio
2. **Crea una rama** para tu característica:
   ```bash
   git checkout -b feature/mi-nueva-caracteristica
   ```
3. **Haz tus cambios** siguiendo las guías de estilo
4. **Escribe tests** si es aplicable
5. **Commit** tus cambios:
   ```bash
   git commit -m "Add: descripción clara de los cambios"
   ```
6. **Push** a tu rama:
   ```bash
   git push origin feature/mi-nueva-caracteristica
   ```
7. **Abre un Pull Request**

## 📋 Guías de Estilo

### Código Python

- Sigue [PEP 8](https://pep8.org/)
- Usa type hints cuando sea posible
- Documenta funciones con docstrings en español (para consistencia con el proyecto)
- Nombres de variables y funciones en inglés (siguiendo convenciones de Python)
- Mantén las líneas bajo 88 caracteres

### Ejemplo de función bien documentada:

```python
def split_range(input_path: Path, output_path: Path, start: int, end: int) -> None:
    """Extrae un rango de páginas (inclusive) en un único PDF.
    
    Args:
        input_path: Ruta al archivo PDF de entrada
        output_path: Ruta donde guardar el archivo resultante
        start: Número de la primera página (1-indexado)
        end: Número de la última página (1-indexado)
        
    Raises:
        ValueError: Si el rango es inválido
    """
```

### Commits

Usa mensajes de commit claros:

- `Add: nueva característica`
- `Fix: corrección de bug específico`
- `Update: actualización de funcionalidad existente`
- `Docs: cambios en documentación`
- `Refactor: reestructuración de código sin cambios funcionales`

## 🧪 Tests

Antes de enviar un PR:

1. Prueba tu código con diferentes tipos de PDF
2. Verifica que no rompas funcionalidad existente
3. Agrega tests para nuevas características

### Configurar entorno de desarrollo:

```bash
# Clonar el repositorio
git clone <url-del-repositorio>
cd split_pdf

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install PyPDF2
```

### Ejecutar tests manualmente:

```bash
# Prueba básica
python split_pdf.py test.pdf --all

# Prueba con rangos
python split_pdf.py test.pdf --range 1-3

# Prueba modo interactivo
python split_pdf.py
```

## 🎯 Áreas donde necesitamos ayuda

- **Manejo de errores**: Mejorar mensajes de error más descriptivos
- **Performance**: Optimización para archivos PDF grandes
- **Compatibilidad**: Testing con diferentes versiones de Python
- **Documentación**: Mejorar ejemplos y guías de uso
- **Tests**: Crear suite de tests automatizados
- **GUI**: Implementar interfaz gráfica
- **Internacionalización**: Soporte para otros idiomas

## 🐛 Proceso de Review

1. Todos los PRs deben ser revisados antes del merge
2. Los tests deben pasar
3. El código debe seguir las guías de estilo
4. La documentación debe estar actualizada

## 📞 ¿Preguntas?

Si tienes preguntas sobre cómo contribuir:

1. Revisa los issues existentes
2. Crea un nuevo issue con la etiqueta "question"
3. Contacta a los mantenedores

## 🏆 Reconocimiento

Todos los contribuyentes serán reconocidos en el README y en las releases notes.

¡Gracias por ayudar a hacer Split PDF mejor! 🙌
