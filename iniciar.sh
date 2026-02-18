#!/bin/bash

echo "========================================"
echo "Sistema de Gestión de Guardias"
echo "Distrito Sanitario Jaén/Jaén Sur"
echo "========================================"
echo ""

echo "Verificando Python..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python no está instalado"
    echo "Por favor instale Python desde https://www.python.org/downloads/"
    exit 1
fi

python3 --version

echo ""
echo "Instalando dependencias..."
pip3 install -r requirements.txt

echo ""
echo "========================================"
echo "Iniciando aplicación..."
echo "========================================"
echo ""
echo "La aplicación se abrirá en tu navegador"
echo "Si no se abre automáticamente, ve a: http://localhost:8501"
echo ""
echo "Usuario: admin"
echo "Contraseña: admin123"
echo ""
echo "Presiona Ctrl+C para detener la aplicación"
echo "========================================"
echo ""

streamlit run app.py
