# 🏥 Sistema de Gestión de Guardias - Distrito Sanitario Jaén/Jaén Sur

Aplicación web para gestionar cambios y cesiones de guardia entre profesionales sanitarios.

## 📋 Características

- ✅ **Sistema de solicitudes** con ID único para cada cambio
- 🔐 **Dos tipos de usuarios**: Administrador y Usuario Normal
- 👥 **Gestión de profesionales** (agregar, editar, eliminar con email)
- 📝 **Solicitud de cambios** por usuarios normales
- 🔔 **Panel de administración** para aprobar/denegar solicitudes
- 📧 **Notificaciones automáticas por email** (Gmail)
- 📊 **Consulta y filtrado** de cambios históricos por estado
- 💾 **Doble almacenamiento**: SQLite + Excel automático
- 🔒 **Seguridad**: Contraseñas hasheadas
- 📱 **Responsive**: Accesible desde cualquier dispositivo
- 📈 **Historial completo** de decisiones con trazabilidad

## 🚀 Instalación

### Requisitos Previos

- Python 3.8 o superior
- Visual Studio Code (recomendado)

### Pasos de Instalación

1. **Clonar o descargar los archivos** en una carpeta de tu ordenador

2. **Abrir Visual Studio Code** y abrir la carpeta del proyecto

3. **Abrir la terminal** en VS Code (Terminal > New Terminal)

4. **Crear un entorno virtual** (opcional pero recomendado):
```bash
python -m venv venv
```

5. **Activar el entorno virtual**:
   - En Windows:
     ```bash
     venv\Scripts\activate
     ```
   - En Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

6. **Instalar las dependencias**:
```bash
pip install -r requirements.txt
```

## ▶️ Ejecutar la Aplicación

### En tu ordenador local:

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

### Para acceso desde otros dispositivos (red local):

```bash
streamlit run app.py --server.address 0.0.0.0
```

Luego accede desde otros dispositivos usando: `http://[TU_IP]:8501`

Para saber tu IP:
- Windows: `ipconfig`
- Mac/Linux: `ifconfig` o `ip addr`

## 🌐 Desplegar en Internet (Streamlit Cloud - GRATIS)

Para que puedas acceder desde cualquier sitio con un enlace:

1. **Crear cuenta en GitHub** (si no tienes): https://github.com

2. **Subir tu proyecto a GitHub**:
   - Crear nuevo repositorio
   - Subir los archivos: `app.py`, `requirements.txt`

3. **Ir a Streamlit Cloud**: https://streamlit.io/cloud

4. **Conectar con GitHub** y seleccionar tu repositorio

5. **Desplegar** - ¡Obtendrás un enlace público como `https://tu-app.streamlit.app`!

### Alternativas de Despliegue Gratuito:

- **Render**: https://render.com (15 minutos de configuración)
- **Railway**: https://railway.app (muy sencillo)
- **PythonAnywhere**: https://www.pythonanywhere.com

## 🔑 Credenciales por Defecto

**Administrador:**  
Usuario: `admin`  
Contraseña: `admin123`

**Usuario Normal:**  
Usuario: `usuario`  
Contraseña: `usuario123`

⚠️ **IMPORTANTE**: Cambia las contraseñas después del primer acceso

## 📂 Estructura de Datos

La aplicación crea automáticamente:

```
proyecto/
│
├── app.py                  # Aplicación principal
├── requirements.txt        # Dependencias
│
└── data/                   # Se crea automáticamente
    ├── guardias.db         # Base de datos SQLite
    └── guardias_backup.xlsx # Backup en Excel
```

## 💡 Cómo Usar la Aplicación

### 0️⃣ Configurar Email (Solo Administrador)

1. Ir a **"⚙️ Configuración"**
2. Seguir la guía **CONFIGURACION_GMAIL.md**
3. Configurar cuenta de Gmail para notificaciones

### 1️⃣ Agregar Profesionales (Solo Administrador)

1. Ir a **"👥 Profesionales"**
2. Pestaña **"➕ Agregar Nuevo"**
3. Completar: Nombre, DNI, SUAP, Email
4. Hacer clic en **"Agregar Profesional"**

### 2️⃣ Solicitar Cambio de Guardia (Usuario Normal)

1. Ir a **"📋 Solicitar Cambio"**
2. Seleccionar profesional que **CEDE** la guardia
3. Seleccionar profesional que **ACEPTA** la guardia
4. Indicar fechas y SUAP correspondientes
5. Añadir observaciones (opcional)
6. Hacer clic en **"📨 Solicitar Cambio de Guardia"**
7. Se genera un **ID único** (ej: SOL-2026-0001)
8. El administrador recibe email automático

### 3️⃣ Aprobar/Denegar Solicitudes (Solo Administrador)

1. Ir a **"🔔 Panel Admin"**
2. Ver lista de solicitudes pendientes
3. Seleccionar ID de solicitud
4. Revisar detalles
5. Elegir: ✅ Aprobar o ❌ Denegar
6. Añadir motivo (opcional)
7. Hacer clic en **"📩 Confirmar Decisión y Enviar Email"**
8. Los profesionales reciben notificación automática

### 4️⃣ Ver Mis Solicitudes (Usuario Normal)

1. Ir a **"📊 Mis Solicitudes"**
2. Ver estado: Pendiente / Aprobada / Denegada
3. Revisar motivo de la decisión

### 5️⃣ Consultar Cambios (Todos)

1. Ir a **"📊 Consultar Cambios"**
2. Seleccionar rango de fechas
3. Hacer clic en **"🔍 Buscar"**
4. Descargar resultados si es necesario

### 6️⃣ Crear Backup

1. Ir a **"⚙️ Configuración"**
2. Hacer clic en **"💾 Generar Backup Excel"**
3. Descargar el archivo generado

## 🔧 Configuración Avanzada

### Cambiar Puerto de Ejecución

Crear archivo `.streamlit/config.toml`:

```toml
[server]
port = 8080
```

### Personalizar Tema

En `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#0066cc"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"
```

## 📊 Tablas de la Base de Datos

### Tabla: profesionales
- `id`: ID único
- `nombre`: Nombre completo
- `dni`: DNI (único)
- `suap`: SUAP asignado
- `email`: Email del profesional
- `activo`: Estado (1=activo, 0=inactivo)

### Tabla: cambios_guardia
- `id`: ID único autoincremental
- `id_solicitud`: ID único de solicitud (ej: SOL-2026-0001)
- `fecha_solicitud`: Fecha y hora de registro
- `profesional_cede_id`: ID profesional que cede
- `profesional_acepta_id`: ID profesional que acepta
- `fecha_cambio`: Fecha del cambio
- `suap_distrito`: SUAP donde se realiza
- `estado`: Estado (pendiente, aprobada, denegada)
- `observaciones`: Comentarios iniciales
- `motivo_decision`: Motivo de aprobación/denegación
- `fecha_decision`: Fecha de la decisión
- `decidido_por`: ID del admin que decidió
- `usuario_solicitante_id`: ID del usuario que solicitó

### Tabla: usuarios
- `id`: ID único
- `username`: Nombre de usuario
- `password`: Contraseña (hasheada)
- `nombre`: Nombre completo
- `email`: Email del usuario
- `rol`: Rol (admin / usuario)

### Tabla: config_email
- `id`: ID único (siempre 1)
- `email_sender`: Email de Gmail
- `email_password`: Contraseña de aplicación
- `smtp_server`: Servidor SMTP
- `smtp_port`: Puerto SMTP

## 🆘 Solución de Problemas

### Error: "streamlit: command not found"
```bash
pip install streamlit
```

### Error: "ModuleNotFoundError: No module named 'openpyxl'"
```bash
pip install -r requirements.txt
```

### La aplicación no se abre automáticamente
Abre manualmente: http://localhost:8501

### No puedo acceder desde otro dispositivo
- Verifica que ambos dispositivos estén en la misma red WiFi
- Usa tu IP local, no localhost
- Desactiva el firewall temporalmente para probar

## 🔐 Seguridad

### Agregar Nuevos Usuarios

Puedes modificar la función `init_database()` en `app.py` para agregar más usuarios:

```python
password_hash = hashlib.sha256("nueva_contraseña".encode()).hexdigest()
c.execute("INSERT INTO usuarios (username, password, nombre, rol) VALUES (?, ?, ?, ?)",
          ("nuevo_usuario", password_hash, "Nombre Completo", "usuario"))
```

### Cambiar Contraseña del Admin

1. Modificar en `app.py` línea ~75
2. O usar un hash generator online y actualizar directamente en la BD

## 📞 Soporte

Si tienes problemas:

1. Verifica que todas las dependencias estén instaladas
2. Comprueba los mensajes de error en la terminal
3. Revisa que Python esté actualizado (3.8+)

## 📝 Notas Importantes

- Los datos se guardan automáticamente en SQLite
- Se crea un backup en Excel con cada operación
- Los profesionales no se eliminan, solo se desactivan
- Las fechas se guardan en formato ISO (YYYY-MM-DD)
- El sistema funciona offline (no requiere internet para operar)

## 🎯 Próximas Mejoras Sugeridas

- [ ] Envío de notificaciones por email
- [ ] Exportar a PDF
- [ ] Calendario visual
- [ ] Estadísticas y gráficos
- [ ] Integración con Google Calendar
- [ ] App móvil nativa

## 📄 Licencia

Uso interno - Distrito Sanitario Jaén/Jaén Sur

---

**Versión:** 2.0 (con sistema de aprobación y notificaciones)  
**Última actualización:** Febrero 2026
