#!/usr/bin/env python3
"""
Script para separar páginas de un PDF.

Uso:
1. Ejecutar sin argumentos (modo interactivo):
   python split_pdf.py

2. Con argumentos de línea de comandos:
   python split_pdf.py archivo.pdf --all
   python split_pdf.py archivo.pdf --range 2-5
   python split_pdf.py archivo.pdf --range 1,3,5-7

3. Arrastrar y soltar: Arrastra un PDF al script y sigue las instrucciones

Requiere: pip install PyPDF2
"""

from __future__ import annotations
from pathlib import Path
from typing import Optional, List
import sys
import argparse

from PyPDF2 import PdfReader, PdfWriter


def split_all_pages(input_path: Path, output_dir: Path) -> None:
    """Crea un PDF por cada página del archivo."""
    reader = PdfReader(str(input_path))
    for i, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        output_file = output_dir / f"{input_path.stem}_page_{i:03d}.pdf"
        with output_file.open("wb") as f:
            writer.write(f)
    print(f"✅ Se han creado {len(reader.pages)} archivos en {output_dir}")


def split_range(input_path: Path, output_path: Path, start: int, end: int) -> None:
    """Extrae un rango de páginas (inclusive) en un único PDF."""
    reader = PdfReader(str(input_path))
    num_pages = len(reader.pages)

    if start < 1 or end > num_pages or start > end:
        raise ValueError(f"Rango inválido. El PDF tiene {num_pages} páginas.")

    writer = PdfWriter()
    for i in range(start - 1, end):
        writer.add_page(reader.pages[i])

    with output_path.open("wb") as f:
        writer.write(f)

    print(f"✅ Se creó el archivo {output_path} con las páginas {start}-{end}")


def split_specific_pages(input_path: Path, output_dir: Path, pages: List[int]) -> None:
    """Extrae páginas específicas, cada una en su propio archivo."""
    reader = PdfReader(str(input_path))
    num_pages = len(reader.pages)
    
    for page_num in pages:
        if page_num < 1 or page_num > num_pages:
            print(f"⚠️ Página {page_num} no existe (el PDF tiene {num_pages} páginas)")
            continue
            
        writer = PdfWriter()
        writer.add_page(reader.pages[page_num - 1])
        output_file = output_dir / f"{input_path.stem}_page_{page_num:03d}.pdf"
        with output_file.open("wb") as f:
            writer.write(f)
        print(f"✅ Extraída página {page_num}")


def parse_range_string(range_str: str) -> List[int]:
    """Convierte una cadena como '1,3,5-7' en una lista de números de página."""
    pages = []
    for part in range_str.split(','):
        part = part.strip()
        if '-' in part:
            start, end = map(int, part.split('-'))
            pages.extend(range(start, end + 1))
        else:
            pages.append(int(part))
    return sorted(set(pages))


def prompt_user() -> tuple[str, Optional[str]]:
    """Pregunta al usuario qué operación desea hacer."""
    print("\nOpciones disponibles:")
    print("A - Separar todas las páginas (un archivo por página)")
    print("R - Extraer un rango de páginas (ej. 2-5)")
    print("S - Extraer páginas específicas (ej. 1,3,5-7)")
    
    choice = input("\n¿Qué deseas hacer? [A/R/S]: ").strip().upper()
    
    if choice == "A":
        return "A", None
    elif choice == "R":
        range_input = input("Ingresa el rango (ej. 2-5): ").strip()
        return "R", range_input
    elif choice == "S":
        pages_input = input("Ingresa las páginas (ej. 1,3,5-7): ").strip()
        return "S", pages_input
    else:
        print("⚠️ Opción inválida.")
        sys.exit(1)


def get_pdf_info(input_path: Path) -> None:
    """Muestra información del PDF."""
    try:
        reader = PdfReader(str(input_path))
        num_pages = len(reader.pages)
        print(f"\n📄 Archivo: {input_path.name}")
        print(f"📊 Total de páginas: {num_pages}")
        
        # Mostrar metadatos si están disponibles
        if reader.metadata:
            if reader.metadata.get('/Title'):
                print(f"📋 Título: {reader.metadata.get('/Title')}")
    except Exception as e:
        print(f"⚠️ No se pudo leer la información del PDF: {e}")


def main() -> None:
    """Punto de entrada del script."""
    parser = argparse.ArgumentParser(description="Separar páginas de un PDF")
    parser.add_argument("input_file", nargs="?", help="Archivo PDF de entrada")
    parser.add_argument("--all", "-a", action="store_true", help="Separar todas las páginas")
    parser.add_argument("--range", "-r", help="Rango de páginas (ej. 2-5 o 1,3,5-7)")
    parser.add_argument("--output", "-o", help="Directorio de salida (por defecto: output)")
    
    args = parser.parse_args()
    
    # Determinar archivo de entrada
    if args.input_file:
        input_path = Path(args.input_file)
    else:
        # Modo interactivo
        while True:
            input_path_str = input("\n📁 Arrastra el PDF aquí o escribe la ruta: ").strip().strip('"')
            if not input_path_str:
                print("⚠️ Debes proporcionar una ruta.")
                continue
            input_path = Path(input_path_str)
            break
    
    # Verificar que el archivo existe
    if not input_path.exists():
        print(f"❌ El archivo no existe: {input_path}")
        sys.exit(1)
    
    if not input_path.suffix.lower() == '.pdf':
        print("❌ El archivo debe ser un PDF.")
        sys.exit(1)
    
    # Mostrar información del PDF
    get_pdf_info(input_path)
    
    # Determinar directorio de salida
    output_dir = Path(args.output) if args.output else Path("output")
    output_dir.mkdir(exist_ok=True)
    
    try:
        # Procesar según argumentos o modo interactivo
        if args.all:
            split_all_pages(input_path, output_dir)
        elif args.range:
            try:
                pages = parse_range_string(args.range)
                if len(set(pages)) == (max(pages) - min(pages) + 1):
                    # Es un rango continuo
                    output_file = output_dir / f"{input_path.stem}_{min(pages)}-{max(pages)}.pdf"
                    split_range(input_path, output_file, min(pages), max(pages))
                else:
                    # Son páginas específicas
                    split_specific_pages(input_path, output_dir, pages)
            except ValueError as e:
                print(f"❌ Error en el formato del rango: {e}")
                sys.exit(1)
        else:
            # Modo interactivo
            mode, user_input = prompt_user()
            
            if mode == "A":
                split_all_pages(input_path, output_dir)
            elif mode == "R" and user_input:
                try:
                    start_str, end_str = user_input.split("-")
                    start, end = int(start_str.strip()), int(end_str.strip())
                    output_file = output_dir / f"{input_path.stem}_{start}-{end}.pdf"
                    split_range(input_path, output_file, start, end)
                except (ValueError, IndexError):
                    print("❌ Rango inválido. Usa formato inicio-fin, por ejemplo 2-5.")
                    sys.exit(1)
            elif mode == "S" and user_input:
                try:
                    pages = parse_range_string(user_input)
                    split_specific_pages(input_path, output_dir, pages)
                except ValueError as e:
                    print(f"❌ Error en el formato: {e}")
                    sys.exit(1)
                    
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
    
    print(f"\n🎉 ¡Proceso completado! Los archivos están en: {output_dir.absolute()}")


if __name__ == "__main__":
    main()
