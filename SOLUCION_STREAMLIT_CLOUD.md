# 🔧 Solución de Errores en Streamlit Cloud

## ❌ ERROR COMÚN: requirements.txt

### Síntoma:
Al desplegar en Streamlit Cloud aparece error relacionado con requirements.txt

### Causa:
El archivo `requirements.txt` antiguo incluía `twilio==8.11.0` que no es necesario para la versión actual (copiar/pegar).

---

## ✅ SOLUCIÓN

### PASO 1: Actualizar requirements.txt

Reemplaza tu `requirements.txt` con este contenido:

```txt
streamlit>=1.31.0
pandas>=2.1.0
openpyxl>=3.1.0
```

**¡ESO ES TODO! Solo 3 líneas.**

---

## 📤 PASO 2: Subir a GitHub

Si ya subiste a GitHub, actualiza:

```cmd
# En tu carpeta del proyecto
git add requirements.txt
git commit -m "Fix requirements.txt para Streamlit Cloud"
git push
```

Streamlit Cloud se actualizará automáticamente en 1-2 minutos.

---

## 🔄 PASO 3: Forzar Redeploy (si es necesario)

Si el error persiste:

1. Ve a tu app en Streamlit Cloud
2. Click en **"⋮"** (menú)
3. Click en **"Reboot app"**
4. Espera 2-3 minutos

---

## 📋 ARCHIVOS NECESARIOS PARA STREAMLIT CLOUD

### Mínimo obligatorio:
```
tu-repo-github/
├── app.py                    ✅ OBLIGATORIO
├── requirements.txt          ✅ OBLIGATORIO (el nuevo)
└── README.md                 ⭕ Opcional
```

### NO subas estos a GitHub:
```
❌ data/                      (archivos locales)
❌ *.db                       (bases de datos locales)
❌ *.xlsx                     (backups locales)
❌ __pycache__/              (cache de Python)
```

El archivo `.gitignore` ya los excluye automáticamente.

---

## 🎯 CONFIGURACIÓN EN STREAMLIT CLOUD

### Primera vez desplegando:

1. **Repository:** `tu-usuario/gestion-guardias-jaen`
2. **Branch:** `main`
3. **Main file path:** `app.py`
4. Click **"Deploy!"**

### Si ya está desplegado:

- Los cambios en GitHub se actualizan automáticamente
- No hagas nada, solo espera 1-2 minutos

---

## 💾 DATOS EN STREAMLIT CLOUD

### ⚠️ IMPORTANTE: Datos efímeros

Streamlit Cloud **reinicia** la app cada cierto tiempo, perdiendo datos.

### SOLUCIÓN: Base de datos persistente

#### Opción A: Sin configuración extra (temporal)
- Úsala para demos y pruebas
- Los datos se pierden al reiniciar

#### Opción B: Google Sheets (gratis)
- Conecta con Google Sheets
- Los datos persisten
- Guía: https://docs.streamlit.io/knowledge-base/tutorials/databases/gcs

#### Opción C: PostgreSQL en Supabase (gratis)
- Base de datos real persistente
- Gratis hasta 500MB
- Más profesional

---

## 🔐 CONTRASEÑAS EN STREAMLIT CLOUD

### Para mantener contraseñas seguras:

1. En Streamlit Cloud, ve a tu app
2. Settings → Secrets
3. Agrega:
```toml
[passwords]
admin = "@1234#"
```

4. Modifica `app.py` para leer desde secrets:
```python
# En lugar de:
password_hash = hashlib.sha256("@1234#".encode()).hexdigest()

# Usa:
import streamlit as st
admin_pass = st.secrets["passwords"]["admin"]
password_hash = hashlib.sha256(admin_pass.encode()).hexdigest()
```

---

## 📱 COMPARTIR TU APP

Una vez desplegada, obtendrás URL como:

```
https://gestion-guardias-jaen-xxxxx.streamlit.app
```

**Comparte este enlace** con quien necesite acceso.

---

## 🆘 OTROS ERRORES COMUNES

### Error: "ModuleNotFoundError: No module named 'openpyxl'"

**Solución:** Asegúrate que `requirements.txt` incluye `openpyxl`

### Error: "Port already in use"

**Solución:** Esto NO pasa en Streamlit Cloud, solo local. Streamlit Cloud maneja los puertos automáticamente.

### Error: App muy lenta

**Causa:** Streamlit Cloud gratis tiene recursos limitados

**Solución:**
- Optimiza consultas a la base de datos
- Usa `@st.cache_data` para datos que no cambian
- O actualiza a plan de pago

### Error: "App sleeping"

**Causa:** Apps gratis duermen tras inactividad

**Solución:**
- Al acceder se despierta automáticamente (tarda 10-20 seg)
- O paga plan para que esté siempre activa

---

## ✅ VERIFICACIÓN FINAL

Checklist para Streamlit Cloud:

- [ ] `app.py` subido a GitHub
- [ ] `requirements.txt` actualizado (solo 3 líneas)
- [ ] `.gitignore` incluido (excluye data/)
- [ ] Repo es público (o tienes plan de pago)
- [ ] App desplegada en Streamlit Cloud
- [ ] URL funciona correctamente
- [ ] Login funciona (admin / @1234#)
- [ ] Puedes agregar profesionales
- [ ] Sistema de solicitudes funciona

---

## 🎯 REQUIREMENTS.TXT CORRECTO

Este es el contenido que DEBE tener:

```txt
streamlit>=1.31.0
pandas>=2.1.0
openpyxl>=3.1.0
```

**Nada más. Solo esas 3 líneas.**

---

## 📞 SI SIGUE FALLANDO

1. **Copia el error exacto** que te aparece
2. **Verifica** que requirements.txt tiene solo esas 3 líneas
3. **Fuerza redeploy** (Reboot app)
4. **Espera** 3-5 minutos

Si aún falla, el error específico ayudará a diagnosticar.

---

**Con este requirements.txt actualizado, debería funcionar perfectamente en Streamlit Cloud** ✅
