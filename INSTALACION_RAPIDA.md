# ⚡ Instalación Rápida - 5 Minutos

## 🪟 Windows

### Opción 1: Automática (Recomendado)

1. **Descargar archivos** y descomprimirlos en una carpeta

2. **Doble clic** en `iniciar.bat`

3. ¡Listo! La aplicación se abrirá automáticamente

### Opción 2: Manual

1. Abrir **PowerShell** o **CMD** en la carpeta del proyecto

2. Ejecutar:
```cmd
pip install -r requirements.txt
streamlit run app.py
```

---

## 🍎 Mac / Linux

### Opción 1: Automática (Recomendado)

1. Abrir **Terminal** en la carpeta del proyecto

2. Ejecutar:
```bash
chmod +x iniciar.sh
./iniciar.sh
```

### Opción 2: Manual

```bash
pip3 install -r requirements.txt
streamlit run app.py
```

---

## 🔐 Primer Acceso

La aplicación se abrirá en: **http://localhost:8501**

**Credenciales:**
- Usuario: `admin`
- Contraseña: `admin123`

---

## ✅ Verificar Instalación

Si ves la pantalla de login con el logo 🏥, ¡todo está correcto!

---

## 🆘 Problemas Comunes

### "Python no está instalado"

**Descargar Python:**
- Windows: https://www.python.org/downloads/
- Mac: `brew install python3` (con Homebrew)
- Linux: `sudo apt install python3 python3-pip`

### "streamlit: command not found"

```bash
pip install streamlit
# O en Mac/Linux:
pip3 install streamlit
```

### El navegador no se abre automáticamente

Abre manualmente: **http://localhost:8501**

---

## 📱 Acceder desde Móvil (misma WiFi)

1. En el ordenador, busca tu IP:
   - Windows: `ipconfig`
   - Mac/Linux: `ifconfig`

2. Busca algo como: `192.168.1.100`

3. En el móvil, abre: `http://192.168.1.100:8501`

---

## 🌐 Publicar en Internet (Gratis)

Ver archivo: **DESPLIEGUE_CLOUD.md**

---

## 📚 Más Información

- **Manual completo:** README.md
- **Ejemplos de uso:** EJEMPLOS_USO.md
- **Despliegue online:** DESPLIEGUE_CLOUD.md

---

**¿Todo listo?** ¡Empieza agregando profesionales en el menú 👥 Profesionales!
