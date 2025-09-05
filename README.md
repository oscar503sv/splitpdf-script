# Split PDF

Un script de Python para separar páginas de archivos PDF de manera fácil y flexible.

## 📋 Características

- **Separar todas las páginas**: Crea un archivo PDF individual por cada página
- **Extraer rangos**: Extrae un rango específico de páginas en un solo archivo
- **Páginas específicas**: Extrae páginas no consecutivas (ej. 1,3,5-7)
- **Múltiples formas de uso**: Línea de comandos, modo interactivo, arrastrar y soltar
- **Información del PDF**: Muestra metadatos y número total de páginas

## 🚀 Instalación

### Requisitos
- Python 3.7 o superior
- PyPDF2

### Configuración con entorno virtual (recomendado)

1. **Clona o descarga el proyecto**:
```bash
git clone <https://github.com/oscar503sv/splitpdf-script.git>
cd splitpdf-script
```

2. **Crea un entorno virtual**:
```bash
# Windows
python -m venv venv

# Linux/Mac
python3 -m venv venv
```

3. **Activa el entorno virtual**:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. **Instala las dependencias**:
```bash
pip install PyPDF2
```

### Instalación directa (sin entorno virtual)
```bash
pip install PyPDF2
```

## 📖 Uso

### 1. Modo interactivo
Ejecuta el script sin argumentos y sigue las instrucciones:
```bash
python split_pdf.py
```

### 2. Línea de comandos
```bash
# Separar todas las páginas
python split_pdf.py documento.pdf --all

# Extraer un rango de páginas (ej. páginas 2-5)
python split_pdf.py documento.pdf --range 2-5

# Extraer páginas específicas
python split_pdf.py documento.pdf --range 1,3,5-7

# Especificar directorio de salida personalizado
python split_pdf.py documento.pdf --all --output mi_carpeta
```

### 3. Arrastrar y soltar
- Arrastra un archivo PDF al script
- Sigue las instrucciones en pantalla

## 📂 Estructura de salida

Los archivos se guardan en la carpeta `output` por defecto:

```
output/
├── documento_page_001.pdf
├── documento_page_002.pdf
├── documento_page_003.pdf
└── ...
```

Para rangos continuos:
```
output/
└── documento_2-5.pdf
```

## 🔧 Opciones

| Opción | Descripción |
|--------|-------------|
| `--all, -a` | Separar todas las páginas (un archivo por página) |
| `--range, -r` | Rango de páginas (ej. 2-5 o 1,3,5-7) |
| `--output, -o` | Directorio de salida (por defecto: output) |

## 📝 Ejemplos

### Separar todas las páginas
```bash
python split_pdf.py mi_documento.pdf --all
```

### Extraer páginas 3 a 8
```bash
python split_pdf.py mi_documento.pdf --range 3-8
```

### Extraer páginas específicas
```bash
python split_pdf.py mi_documento.py --range 1,3,5,10-15
```

### Guardar en carpeta personalizada
```bash
python split_pdf.py mi_documento.pdf --all --output resultados
```

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - mira el archivo [LICENSE](LICENSE) para más detalles.

## 🐛 Reportar problemas

Si encuentras algún problema o tienes sugerencias, por favor abre un [issue](../../issues).

## ✨ Características futuras

- [ ] Soporte para protección con contraseña
- [ ] Interfaz gráfica (GUI)
- [ ] Soporte para otros formatos de documentos
- [ ] Compresión de archivos de salida
- [ ] Previsualización de páginas

## 👨‍💻 Autor

**Ozkar** - [@oscar503sv](https://github.com/oscar503sv)
