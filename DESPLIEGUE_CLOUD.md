# 🌐 Guía de Despliegue en Streamlit Cloud (GRATIS)

Esta guía te ayudará a publicar tu aplicación en internet de forma gratuita para acceder desde cualquier dispositivo con un enlace.

## 📋 Requisitos Previos

- Una cuenta de GitHub (gratis)
- Una cuenta de Streamlit Cloud (gratis)
- Los archivos: `app.py` y `requirements.txt`

## 🚀 Pasos para Desplegar

### Paso 1: Crear Cuenta en GitHub

1. Ve a https://github.com
2. Haz clic en "Sign up" (Registrarse)
3. Completa el formulario de registro
4. Verifica tu email

### Paso 2: Crear un Nuevo Repositorio

1. Una vez en GitHub, haz clic en el botón **"+"** (arriba a la derecha)
2. Selecciona **"New repository"**
3. Completa los datos:
   - **Repository name:** `gestion-guardias-jaen`
   - **Description:** "Sistema de gestión de guardias sanitarias"
   - ✅ Marca **"Public"**
   - ✅ Marca **"Add a README file"**
4. Haz clic en **"Create repository"**

### Paso 3: Subir los Archivos

**Opción A: Interfaz Web (Más fácil)**

1. En tu repositorio, haz clic en **"Add file"** > **"Upload files"**
2. Arrastra o selecciona estos archivos:
   - `app.py`
   - `requirements.txt`
3. Escribe un mensaje: "Subir aplicación de guardias"
4. Haz clic en **"Commit changes"**

**Opción B: Git desde la Terminal (Avanzado)**

```bash
# Inicializar repositorio local
git init

# Agregar archivos
git add app.py requirements.txt

# Hacer commit
git commit -m "Subir aplicación de guardias"

# Conectar con GitHub
git remote add origin https://github.com/TU_USUARIO/gestion-guardias-jaen.git

# Subir archivos
git branch -M main
git push -u origin main
```

### Paso 4: Crear Cuenta en Streamlit Cloud

1. Ve a https://streamlit.io/cloud
2. Haz clic en **"Sign up"**
3. **Importante:** Selecciona **"Continue with GitHub"**
4. Autoriza a Streamlit Cloud para acceder a tu cuenta de GitHub

### Paso 5: Desplegar tu Aplicación

1. En Streamlit Cloud, haz clic en **"New app"**
2. Completa los campos:
   - **Repository:** Selecciona `gestion-guardias-jaen`
   - **Branch:** `main`
   - **Main file path:** `app.py`
3. Haz clic en **"Deploy!"**
4. **¡Espera unos minutos!** Streamlit instalará las dependencias y lanzará tu app

### Paso 6: Obtener tu Enlace

Una vez desplegada, obtendrás un enlace como:

```
https://gestion-guardias-jaen-XXXXX.streamlit.app
```

**¡Este enlace lo puedes compartir con quien quieras!**

## 🔧 Configuración Adicional

### Personalizar la URL

Por defecto, Streamlit genera una URL aleatoria. Para personalizarla:

1. Ve a **Settings** en tu app de Streamlit Cloud
2. En **General** > **App URL**, puedes cambiar el subdominio

### Configurar Secrets (Contraseñas Seguras)

Para no exponer contraseñas en el código:

1. En Streamlit Cloud, ve a tu app
2. Haz clic en **"Settings"** > **"Secrets"**
3. Agrega:
```toml
[passwords]
admin_password = "tu_contraseña_segura_aquí"
```

4. Modifica `app.py` para leer desde secrets:
```python
import streamlit as st

# En lugar de password hardcoded:
admin_password = st.secrets["passwords"]["admin_password"]
```

## 📱 Acceso desde Móviles

Tu aplicación será responsive y funcionará perfectamente en:
- 📱 Smartphones
- 💻 Tablets
- 🖥️ Ordenadores

Solo necesitas compartir el enlace.

## 🔄 Actualizar la Aplicación

Cada vez que hagas cambios:

1. **Opción A: GitHub Web**
   - Ve a tu repositorio
   - Haz clic en `app.py`
   - Haz clic en el icono del lápiz (editar)
   - Haz los cambios
   - Haz clic en "Commit changes"

2. **Opción B: Git**
   ```bash
   git add app.py
   git commit -m "Actualización de la app"
   git push
   ```

**¡Streamlit Cloud detectará los cambios y actualizará automáticamente!**

## 💾 Persistencia de Datos

⚠️ **IMPORTANTE:** Streamlit Cloud es efímero, los datos se pueden perder.

### Soluciones para Datos Permanentes:

#### Opción 1: Google Sheets (Recomendado para empezar)

1. Instala dependencias adicionales:
```txt
# Agregar a requirements.txt
gspread
oauth2client
```

2. Sigue el tutorial: https://docs.streamlit.io/knowledge-base/tutorials/databases/gcs

#### Opción 2: Base de Datos Externa

- **PostgreSQL:** Usar Supabase (gratis) - https://supabase.com
- **MongoDB:** Usar MongoDB Atlas (gratis) - https://www.mongodb.com/atlas

#### Opción 3: Streamlit Cloud Storage (Próximamente)

Streamlit está desarrollando almacenamiento persistente nativo.

## 🔐 Seguridad

### Restringir Acceso

Si quieres que solo ciertos usuarios accedan:

1. Implementa autenticación con emails específicos
2. Usa `streamlit-authenticator` package
3. O despliega en un servidor privado

### HTTPS Automático

✅ Streamlit Cloud proporciona HTTPS automáticamente (conexión segura)

## 📊 Monitoreo

Streamlit Cloud te permite:
- Ver logs en tiempo real
- Monitorear uso de recursos
- Ver estadísticas de visitantes

Ve a tu app > **"Manage app"** > **"Logs"**

## 🆘 Solución de Problemas

### Error: "Module not found"

Asegúrate de que todas las dependencias estén en `requirements.txt`

### La app no se actualiza

1. Fuerza un redeploy: Settings > Reboot app
2. Verifica que los cambios estén en GitHub

### Límites de Streamlit Cloud (Plan Gratuito)

- ✅ Apps ilimitadas
- ✅ 1GB de recursos por app
- ✅ Repositorios públicos
- ⚠️ Apps inactivas por 7 días se duermen (se despiertan al acceder)

## 🎯 Alternativas a Streamlit Cloud

Si necesitas más recursos o datos persistentes:

### 1. Railway.app (Recomendado)
- ✅ 5$ de crédito gratis al mes
- ✅ Base de datos PostgreSQL incluida
- ✅ Muy fácil de usar

**Pasos:**
1. Ve a https://railway.app
2. "Start a New Project"
3. "Deploy from GitHub repo"
4. Selecciona tu repositorio
5. Railway detecta Streamlit automáticamente

### 2. Render.com
- ✅ Plan gratuito
- ✅ PostgreSQL gratis (90 días)
- ⚠️ Apps se duermen tras inactividad

**Pasos:**
1. Ve a https://render.com
2. "New" > "Web Service"
3. Conecta GitHub
4. Selecciona repositorio
5. Build Command: `pip install -r requirements.txt`
6. Start Command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

### 3. Heroku
- ⚠️ Ya no tiene plan gratuito
- 💰 Desde 7$/mes

## 📞 Recursos Adicionales

- **Documentación Streamlit:** https://docs.streamlit.io
- **Foro de Streamlit:** https://discuss.streamlit.io
- **Ejemplos de Apps:** https://streamlit.io/gallery

## ✅ Checklist Final

Antes de desplegar, verifica:

- [ ] `app.py` funciona localmente
- [ ] `requirements.txt` tiene todas las dependencias
- [ ] Usuario y contraseña por defecto están documentados
- [ ] Has probado todas las funcionalidades
- [ ] Has creado un README con instrucciones

## 🎉 ¡Listo!

Una vez desplegado, tendrás:

✅ Una URL pública accesible 24/7
✅ Acceso desde cualquier dispositivo
✅ Sin necesidad de servidor propio
✅ Actualizaciones automáticas desde GitHub
✅ HTTPS incluido
✅ ¡Totalmente GRATIS!

---

**¿Necesitas ayuda?** Deja un issue en tu repositorio de GitHub o busca en el foro de Streamlit.
