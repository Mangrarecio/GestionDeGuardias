# 📘 Guía Completa de Instalación - Desde Cero

Esta guía te llevará paso a paso desde la descarga hasta tener la aplicación funcionando.

---

## 📂 PASO 1: Crear Carpeta del Proyecto

### En Windows:

1. Abre el **Explorador de archivos**
2. Ve a **Mis Documentos** (o **Documentos**)
3. Haz clic derecho → **Nuevo** → **Carpeta**
4. Nómbrala: `GestionGuardias`
5. Abre la carpeta `GestionGuardias`

**Ruta completa:**
```
C:\Users\TuUsuario\Documents\GestionGuardias
```

---

## 📥 PASO 2: Descargar Archivos

Descarga TODOS estos archivos y guárdalos en la carpeta `GestionGuardias`:

### ✅ Archivos Principales (OBLIGATORIOS):

1. **app.py** - La aplicación principal
2. **requirements.txt** - Lista de dependencias

### 📄 Archivos de Documentación (Recomendados):

3. **README.md** - Manual completo
4. **NOVEDADES_V2.md** - Nuevas características
5. **CONFIGURACION_GMAIL.md** - Guía de email
6. **INSTALACION_RAPIDA.md** - Guía rápida
7. **EJEMPLOS_USO.md** - Ejemplos prácticos
8. **DESPLIEGUE_CLOUD.md** - Para publicar online
9. **.gitignore** - Para GitHub

### 🚀 Scripts de Inicio (Opcionales):

10. **iniciar.bat** - Para Windows
11. **iniciar.sh** - Para Mac/Linux

---

## 📁 Estructura Final de la Carpeta

Después de descargar todo, tu carpeta debe verse así:

```
GestionGuardias/
│
├── app.py                          ← PRINCIPAL
├── requirements.txt                ← PRINCIPAL
│
├── README.md
├── NOVEDADES_V2.md
├── CONFIGURACION_GMAIL.md
├── INSTALACION_RAPIDA.md
├── EJEMPLOS_USO.md
├── DESPLIEGUE_CLOUD.md
├── .gitignore
│
├── iniciar.bat
└── iniciar.sh
```

⚠️ **IMPORTANTE:** Los únicos archivos **obligatorios** son `app.py` y `requirements.txt`

---

## 🐍 PASO 3: Instalar Python

### ¿Ya tienes Python?

Verifica abriendo **CMD** (Símbolo del sistema):

1. Presiona **Windows + R**
2. Escribe: `cmd`
3. Presiona Enter
4. Escribe: `python --version`
5. Presiona Enter

**Si ves algo como:** `Python 3.11.5` → ✅ Ya tienes Python, salta al PASO 4

**Si ves un error** → ❌ Necesitas instalar Python

---

### Instalar Python (si no lo tienes):

1. Ve a: https://www.python.org/downloads/
2. Haz clic en el botón amarillo **"Download Python 3.x.x"**
3. **IMPORTANTE:** En la instalación:
   - ✅ Marca **"Add Python to PATH"** (¡MUY IMPORTANTE!)
   - Haz clic en **"Install Now"**
4. Espera a que termine
5. Cierra la ventana de instalación

**Verificar instalación:**
```cmd
python --version
```

Deberías ver: `Python 3.11.x` o similar

---

## 📦 PASO 4: Instalar Dependencias

### Método 1: Usando el Script (Más Fácil)

1. Ve a la carpeta `GestionGuardias`
2. Haz **doble clic** en `iniciar.bat`
3. ¡Listo! Se instala todo automáticamente

### Método 2: Manual

1. Abre **CMD** (Símbolo del sistema)
2. Navega a tu carpeta:
   ```cmd
   cd C:\Users\TuUsuario\Documents\GestionGuardias
   ```
   
3. Instala las dependencias:
   ```cmd
   pip install -r requirements.txt
   ```

**Deberías ver:**
```
Installing collected packages: streamlit, pandas, openpyxl
Successfully installed streamlit-1.31.0 pandas-2.1.4 openpyxl-3.1.2
```

---

## ▶️ PASO 5: Iniciar la Aplicación

### Método 1: Usando el Script (Más Fácil)

1. Haz **doble clic** en `iniciar.bat`
2. Se abrirá una ventana negra (CMD)
3. Tu navegador se abrirá automáticamente con la aplicación
4. Si no se abre, ve a: http://localhost:8501

### Método 2: Manual

1. Abre **CMD** en la carpeta del proyecto
2. Ejecuta:
   ```cmd
   streamlit run app.py
   ```
3. Ve a: http://localhost:8501

---

## 🔐 PASO 6: Primer Inicio de Sesión

La aplicación se abrirá en tu navegador.

**Pantalla de Login:**

### Como Administrador:
```
Usuario: admin
Contraseña: admin123
```

### Como Usuario Normal:
```
Usuario: usuario
Contraseña: usuario123
```

**Recomendación:** Empieza como admin para configurar todo.

---

## ⚙️ PASO 7: Configuración Inicial (Administrador)

### 7.1 Configurar Email (Opcional pero recomendado)

1. Inicia sesión como **admin**
2. Ve a **⚙️ Configuración**
3. Lee la sección **"📧 Configuración de Email (Gmail)"**
4. Sigue la guía **CONFIGURACION_GMAIL.md** (muy importante)
5. Guarda la configuración

**Si no configuras email:** La app funciona igual, pero sin notificaciones automáticas.

---

### 7.2 Agregar Profesionales

1. Ve a **👥 Profesionales**
2. Pestaña **"➕ Agregar Nuevo"**
3. Completa los datos:

**Ejemplo 1:**
```
Nombre Completo: María García López
DNI: 12345678A
SUAP Asignado: Jaén Norte
Email: maria.garcia@ejemplo.com
```

4. Haz clic en **"➕ Agregar Profesional"**
5. Repite para agregar más profesionales (mínimo 2)

---

## 🎯 PASO 8: Probar la Aplicación

### Como Usuario Normal:

1. **Cierra sesión** (botón 🚪 en la barra lateral)
2. Inicia sesión como **usuario** / **usuario123**
3. Ve a **📋 Solicitar Cambio**
4. Llena el formulario
5. Haz clic en **"📨 Solicitar Cambio de Guardia"**
6. Verás el ID: `SOL-2026-0001`

### Como Administrador:

1. Cierra sesión
2. Inicia sesión como **admin** / **admin123**
3. Ve a **🔔 Panel Admin**
4. Verás la solicitud pendiente
5. Selecciona el ID: `SOL-2026-0001`
6. Elige **✅ Aprobar** o **❌ Denegar**
7. Añade un motivo (opcional)
8. Haz clic en **"📩 Confirmar Decisión y Enviar Email"**

**Si configuraste email:** Los profesionales recibirán notificación automática.

---

## 🛑 PASO 9: Detener la Aplicación

Cuando termines de usar la aplicación:

1. Ve a la ventana **CMD** (ventana negra)
2. Presiona **Ctrl + C**
3. Confirma con **S** (Sí)
4. La aplicación se detendrá

**Para volver a iniciarla:** Doble clic en `iniciar.bat`

---

## 📊 PASO 10: Acceder a los Datos

La primera vez que ejecutes la app, se creará automáticamente:

```
GestionGuardias/
│
├── app.py
├── requirements.txt
│
└── data/                           ← SE CREA AUTOMÁTICAMENTE
    ├── guardias.db                 ← Base de datos SQLite
    └── guardias_backup.xlsx        ← Excel de respaldo
```

### Ver el Excel:

1. Ve a la carpeta `data`
2. Abre `guardias_backup.xlsx` con Excel
3. Verás dos hojas:
   - **Profesionales** - Lista de profesionales
   - **Cambios_Guardia** - Registro de cambios

---

## 🔄 PASO 11: Crear Backup Manual

1. Inicia la aplicación
2. Inicia sesión como **admin**
3. Ve a **⚙️ Configuración**
4. Haz clic en **"💾 Generar Backup Excel"**
5. Haz clic en **"📥 Descargar Backup"**
6. Guarda el archivo en un lugar seguro

**Recomendación:** Haz backups semanales.

---

## 📱 PASO 12: Acceder desde Otros Dispositivos (Red Local)

### Para acceder desde tu móvil/tablet en la misma WiFi:

1. En tu PC, abre **CMD**
2. Escribe: `ipconfig`
3. Busca **"Dirección IPv4"**, ejemplo: `192.168.1.100`
4. En el móvil/tablet, abre el navegador
5. Ve a: `http://192.168.1.100:8501`

**Nota:** Ambos dispositivos deben estar en la misma red WiFi.

---

## 🌐 PRÓXIMOS PASOS (Avanzado)

Ahora que ya funciona en tu PC, puedes:

### Opción A: Publicar en Internet (Gratis)
- Sigue la guía: **DESPLIEGUE_CLOUD.md**
- Usa Streamlit Cloud o Railway
- Acceso desde cualquier lugar con un enlace

### Opción B: Crear Ejecutable de Windows
- Continúa en la siguiente sección de esta guía
- Crea un .exe para distribuir sin instalar Python

### Opción C: Subir a GitHub
- Continúa en la sección de GitHub de esta guía
- Mantén tu código en la nube
- Colabora con otros

---

## ✅ Verificación Final

Marca cada punto que hayas completado:

- [ ] Creé la carpeta `GestionGuardias`
- [ ] Descargué todos los archivos
- [ ] Instalé Python 3.x
- [ ] Instalé las dependencias (requirements.txt)
- [ ] Ejecuté la aplicación (app.py)
- [ ] Inicié sesión como admin
- [ ] Agregué al menos 2 profesionales
- [ ] Probé crear una solicitud como usuario
- [ ] Probé aprobar/denegar como admin
- [ ] Configuré email (opcional)
- [ ] Accedí desde otro dispositivo (opcional)

---

## 🆘 Problemas Comunes

### Error: "python no se reconoce"

**Solución:**
1. Reinstala Python
2. **Marca** "Add Python to PATH"
3. Reinicia el CMD

---

### Error: "streamlit no se reconoce"

**Solución:**
```cmd
pip install streamlit
```

---

### La aplicación no se abre

**Solución:**
1. Abre manualmente: http://localhost:8501
2. Verifica que no haya otro programa en el puerto 8501

---

### Error al enviar emails

**Solución:**
1. Revisa **CONFIGURACION_GMAIL.md**
2. Usa contraseña de aplicación, NO tu contraseña normal
3. Activa verificación en 2 pasos en Gmail

---

## 📞 Soporte

Si tienes problemas:

1. Revisa esta guía paso a paso
2. Lee el **README.md** completo
3. Revisa **EJEMPLOS_USO.md** para casos específicos
4. Busca el error en Google

---

## 🎉 ¡Felicidades!

Si llegaste hasta aquí, ya tienes la aplicación funcionando.

**Siguiente:** Sigue leyendo para aprender a:
- Subir a GitHub
- Publicar online con Streamlit Cloud
- Crear ejecutable de Windows

---

# 🔧 PARTE 2: Configuración Avanzada

---

## 📤 SUBIR A GITHUB

### ¿Qué es GitHub?

GitHub es una plataforma para guardar y compartir código. Te permitirá:
- Tener tu código en la nube (backup)
- Acceder desde cualquier PC
- Publicar la app online (gratis)
- Colaborar con otros

---

### PASO 1: Crear Cuenta en GitHub

1. Ve a: https://github.com
2. Haz clic en **"Sign up"**
3. Completa el registro:
   - Email
   - Contraseña
   - Nombre de usuario (ej: `tu-nombre`)
4. Verifica tu email
5. Completa el tutorial inicial (opcional)

---

### PASO 2: Instalar Git en Windows

1. Ve a: https://git-scm.com/download/win
2. Descarga **"64-bit Git for Windows Setup"**
3. Ejecuta el instalador
4. **Importante:** En todas las pantallas, deja las opciones por defecto
5. Haz clic en **"Next"** hasta finalizar
6. Haz clic en **"Finish"**

**Verificar instalación:**
```cmd
git --version
```

Deberías ver: `git version 2.x.x`

---

### PASO 3: Configurar Git (Primera vez)

Abre **CMD** y ejecuta:

```cmd
git config --global user.name "Tu Nombre"
git config --global user.email "tu-email@ejemplo.com"
```

**Ejemplo:**
```cmd
git config --global user.name "Juan Pérez"
git config --global user.email "juan.perez@gmail.com"
```

---

### PASO 4: Crear Repositorio en GitHub

1. Ve a: https://github.com
2. Inicia sesión
3. Haz clic en el **"+"** (arriba derecha)
4. Selecciona **"New repository"**
5. Completa:
   - **Repository name:** `gestion-guardias-jaen`
   - **Description:** "Sistema de gestión de guardias sanitarias"
   - ✅ Marca **"Public"** (para usar Streamlit Cloud gratis)
   - ⬜ **NO** marques "Add a README file"
6. Haz clic en **"Create repository"**

---

### PASO 5: Subir Tu Proyecto a GitHub

1. Abre **CMD** (o Git Bash)
2. Navega a tu carpeta:
   ```cmd
   cd C:\Users\TuUsuario\Documents\GestionGuardias
   ```

3. Inicializa Git:
   ```cmd
   git init
   ```

4. Añade todos los archivos:
   ```cmd
   git add .
   ```

5. Haz el primer commit:
   ```cmd
   git commit -m "Primera versión del sistema de guardias"
   ```

6. Conecta con GitHub (reemplaza TU-USUARIO):
   ```cmd
   git remote add origin https://github.com/TU-USUARIO/gestion-guardias-jaen.git
   ```
   
   **Ejemplo:**
   ```cmd
   git remote add origin https://github.com/juan-perez/gestion-guardias-jaen.git
   ```

7. Sube los archivos:
   ```cmd
   git branch -M main
   git push -u origin main
   ```

8. **Ingresa tus credenciales de GitHub** cuando te las pida

---

### PASO 6: Verificar en GitHub

1. Ve a: https://github.com/TU-USUARIO/gestion-guardias-jaen
2. Deberías ver todos tus archivos
3. ✅ ¡Proyecto en GitHub!

---

## 🌐 PUBLICAR CON STREAMLIT CLOUD (GRATIS)

### ¿Qué es Streamlit Cloud?

Un servicio gratuito que publica tu aplicación en internet.

**Obtendrás:**
- URL pública (ej: `https://gestion-guardias.streamlit.app`)
- Acceso desde cualquier dispositivo
- Actualización automática desde GitHub
- HTTPS incluido

---

### PASO 1: Crear Cuenta en Streamlit Cloud

1. Ve a: https://streamlit.io/cloud
2. Haz clic en **"Sign up"**
3. **MUY IMPORTANTE:** Selecciona **"Continue with GitHub"**
4. Autoriza a Streamlit Cloud
5. Completa el perfil (opcional)

---

### PASO 2: Desplegar la Aplicación

1. En Streamlit Cloud, haz clic en **"New app"**
2. Completa:
   - **Repository:** `tu-usuario/gestion-guardias-jaen`
   - **Branch:** `main`
   - **Main file path:** `app.py`
3. Haz clic en **"Deploy!"**
4. **Espera 2-5 minutos** mientras se instala todo

---

### PASO 3: Obtener Tu Enlace

Una vez desplegada, obtendrás un enlace como:

```
https://gestion-guardias-jaen-xxxxx.streamlit.app
```

**¡Este enlace lo puedes compartir con quien quieras!**

---

### PASO 4: Configurar Secrets (Importante para Email)

Para que funcione el email en Streamlit Cloud:

1. En tu app de Streamlit Cloud, haz clic en **"Settings"**
2. Ve a **"Secrets"**
3. Añade:
   ```toml
   [email]
   sender = "tu-email@gmail.com"
   password = "tu-contraseña-de-aplicacion"
   ```
4. Guarda

**Nota:** Tendrás que modificar `app.py` para leer desde secrets en vez de desde la base de datos.

---

### PASO 5: Actualizar la Aplicación

Cada vez que hagas cambios:

1. Edita tus archivos localmente
2. Sube a GitHub:
   ```cmd
   git add .
   git commit -m "Descripción del cambio"
   git push
   ```
3. Streamlit Cloud se actualiza automáticamente en 1-2 minutos

---

## 💻 CREAR EJECUTABLE DE WINDOWS (.EXE)

### ¿Para qué?

Crear un .exe te permite:
- Distribuir la app sin instalar Python
- Ejecutar con doble clic
- Compartir con usuarios no técnicos

---

### PASO 1: Instalar PyInstaller

```cmd
pip install pyinstaller
```

---

### PASO 2: Crear el Ejecutable

1. Navega a tu carpeta:
   ```cmd
   cd C:\Users\TuUsuario\Documents\GestionGuardias
   ```

2. Ejecuta PyInstaller:
   ```cmd
   pyinstaller --onefile --windowed --add-data "app.py;." app.py
   ```

3. Espera (puede tardar 2-5 minutos)

---

### PASO 3: Encontrar el .EXE

El ejecutable estará en:
```
GestionGuardias/
└── dist/
    └── app.exe    ← AQUÍ ESTÁ
```

---

### PASO 4: Distribuir

Para compartir la aplicación:

1. Copia toda la carpeta `dist`
2. Renómbrala a `GestionGuardias-Portable`
3. Incluye:
   - `app.exe`
   - Carpeta `data` (si existe)
   - `README.md`
4. Comprime en ZIP
5. Comparte el ZIP

**Al ejecutar `app.exe`:**
- Se abrirá automáticamente en el navegador
- Todo funciona igual que antes

---

## 📋 RESUMEN FINAL

Has aprendido a:

✅ Instalar y ejecutar la aplicación localmente  
✅ Configurar email para notificaciones  
✅ Agregar profesionales y probar solicitudes  
✅ Subir tu proyecto a GitHub  
✅ Publicar en Streamlit Cloud (acceso mundial)  
✅ Crear ejecutable de Windows  

---

## 🎯 Siguiente Nivel

### Mejoras Sugeridas:

1. **Agregar más usuarios**
   - Modifica `app.py` para crear más cuentas

2. **Personalizar diseño**
   - Edita colores en `.streamlit/config.toml`

3. **Añadir estadísticas**
   - Gráficos de cambios por mes
   - Ranking de profesionales

4. **Integración con Calendar**
   - Google Calendar API
   - Sincronización automática

---

## 📞 Contacto y Soporte

Si tienes dudas:

1. Revisa **README.md**
2. Lee **EJEMPLOS_USO.md**
3. Consulta **CONFIGURACION_GMAIL.md**
4. Busca en Google el error específico
5. Pregunta en el foro de Streamlit: https://discuss.streamlit.io

---

**¡Felicidades por completar la guía completa!** 🎉

Ahora tienes un sistema profesional de gestión de guardias con:
- ✅ Aplicación funcionando
- ✅ Código en GitHub
- ✅ Publicado en internet
- ✅ Ejecutable de Windows

**¡Disfruta tu aplicación!** 🏥✨
