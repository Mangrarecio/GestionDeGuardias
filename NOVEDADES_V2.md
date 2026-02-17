# 🎉 Nuevas Características - Versión 2.0

## 📋 Resumen de Cambios

La versión 2.0 del Sistema de Gestión de Guardias incluye un **sistema completo de aprobación de solicitudes** con notificaciones automáticas por email.

---

## 🆕 ¿Qué hay de nuevo?

### 1. 🔐 Dos Tipos de Usuarios

**Antes (v1.0):**
- Solo había un tipo de usuario (admin)
- Todos podían registrar cambios directamente

**Ahora (v2.0):**
- **Administrador**: Aprueba/deniega solicitudes
- **Usuario Normal**: Solicita cambios de guardia

**Credenciales:**
```
Administrador:
- Usuario: admin
- Contraseña: admin123

Usuario Normal:
- Usuario: usuario
- Contraseña: usuario123
```

---

### 2. 📨 Sistema de Solicitudes con ID Único

**Antes (v1.0):**
- Cambios se registraban directamente
- No había proceso de aprobación

**Ahora (v2.0):**
- Cada solicitud tiene un **ID único** (ej: SOL-2026-0001)
- Estados: **Pendiente**, **Aprobada**, **Denegada**
- Flujo: Solicitud → Revisión → Decisión

**Ejemplo de flujo:**
```
Usuario crea solicitud → ID: SOL-2026-0001
                      ↓
              Estado: Pendiente ⏳
                      ↓
         Admin revisa en Panel Admin
                      ↓
            ✅ Aprueba / ❌ Deniega
                      ↓
        Estado actualizado + Email enviado
```

---

### 3. 📧 Notificaciones Automáticas por Email

**Nueva funcionalidad:**

#### Al crear solicitud:
- ✉️ Email al **administrador** con detalles de la solicitud
- Incluye: ID, profesionales, fechas, SUAP

#### Al aprobar/denegar:
- ✉️ Email a **profesionales involucrados**
- ✉️ Email al **usuario solicitante**
- Incluye: Decisión, motivo, detalles completos

**Configuración:**
- Usa Gmail con contraseñas de aplicación
- Guía completa en: `CONFIGURACION_GMAIL.md`

---

### 4. 🔔 Panel de Administración (Solo Admin)

**Nueva página:** 🔔 Panel Admin

**Funcionalidades:**
- Ver todas las solicitudes pendientes
- Revisar detalles de cada solicitud
- Aprobar con un clic usando el ID
- Denegar con un clic usando el ID
- Añadir motivo/comentario opcional
- Ver historial de las últimas 10 decisiones

**Proceso simplificado:**
1. Seleccionar ID de solicitud
2. Ver detalles automáticamente
3. Elegir: ✅ Aprobar o ❌ Denegar
4. Añadir motivo (opcional)
5. Clic en "Confirmar Decisión"
6. ¡Listo! Email enviado automáticamente

---

### 5. 📊 Mis Solicitudes (Usuarios Normales)

**Nueva página:** 📊 Mis Solicitudes

**Funcionalidades:**
- Ver tus solicitudes personales
- Filtradas por estado:
  - ⏳ **Pendientes**
  - ✅ **Aprobadas**
  - ❌ **Denegadas**
- Ver motivo de la decisión
- Ver fecha de decisión
- Estadísticas personales

---

### 6. ⚙️ Mi Perfil (Usuarios Normales)

**Nueva página:** ⚙️ Mi Perfil

**Funcionalidades:**
- Actualizar nombre
- Configurar email personal
- Cambiar contraseña
- Ver información de usuario

---

### 7. 📧 Gestión de Emails en Profesionales

**Nuevo campo:**
- Campo "Email" en profesionales
- Usado para enviar notificaciones
- Opcional al agregar profesional
- Editable en cualquier momento

---

### 8. ⚙️ Configuración de Email (Solo Admin)

**Nueva sección en Configuración:**

**Funcionalidades:**
- Configurar cuenta de Gmail
- Usar contraseñas de aplicación (seguro)
- Probar envío automático
- Ver guía paso a paso

---

## 📊 Comparación v1.0 vs v2.0

| Característica | v1.0 | v2.0 |
|----------------|------|------|
| Tipos de usuario | 1 (admin) | 2 (admin + usuario) |
| Registro de cambios | Directo | Con aprobación |
| ID único | ❌ No | ✅ Sí (SOL-YYYY-XXXX) |
| Estados | Básico | Pendiente/Aprobada/Denegada |
| Notificaciones | ❌ No | ✅ Email automático |
| Panel Admin | ❌ No | ✅ Sí |
| Mis Solicitudes | ❌ No | ✅ Sí |
| Email profesionales | ❌ No | ✅ Sí |
| Trazabilidad | Básica | Completa (quién, cuándo, por qué) |

---

## 🎯 Casos de Uso

### Caso 1: Usuario Normal Solicita Cambio

**Pasos:**
1. Usuario inicia sesión
2. Va a "📋 Solicitar Cambio"
3. Completa formulario
4. Clic en "📨 Solicitar Cambio"
5. Ve mensaje: "Solicitud SOL-2026-0001 enviada"
6. Administrador recibe email automático
7. Usuario puede ver estado en "📊 Mis Solicitudes"

---

### Caso 2: Admin Aprueba Solicitud

**Pasos:**
1. Admin recibe email con nueva solicitud
2. Inicia sesión
3. Va a "🔔 Panel Admin"
4. Ve solicitud SOL-2026-0001 pendiente
5. Selecciona el ID
6. Revisa detalles
7. Elige "✅ Aprobar"
8. Añade motivo: "Aprobado por dirección"
9. Clic en "📩 Confirmar Decisión"
10. Profesionales y usuario reciben email automático

---

### Caso 3: Admin Deniega Solicitud

**Pasos:**
1. Admin va a "🔔 Panel Admin"
2. Selecciona SOL-2026-0002
3. Elige "❌ Denegar"
4. Añade motivo: "No hay cobertura disponible"
5. Confirma decisión
6. Email enviado automáticamente

---

## 📁 Nuevas Columnas en Excel

El backup en Excel ahora incluye:

**Hoja "Profesionales":**
- Email (nueva columna)

**Hoja "Cambios_Guardia":**
- id_solicitud (ej: SOL-2026-0001)
- estado (pendiente/aprobada/denegada)
- motivo_decision
- fecha_decision
- decidido_por
- usuario_solicitante_id

---

## 🔄 Migración desde v1.0

Si tienes datos de la versión 1.0:

1. **Los datos existentes se mantienen**
2. Las tablas se actualizan automáticamente
3. Los cambios antiguos tendrán:
   - estado = "pendiente" (puedes actualizarlos manualmente)
   - id_solicitud = generado automáticamente

**No es necesario borrar nada**, la migración es automática.

---

## 🔐 Seguridad Mejorada

### v2.0 incluye:

1. **Roles diferenciados**
   - Admin: acceso completo
   - Usuario: acceso limitado

2. **Contraseñas de aplicación Gmail**
   - No usa contraseña real de Gmail
   - Se puede revocar en cualquier momento

3. **Trazabilidad completa**
   - Quién solicitó
   - Quién decidió
   - Cuándo se decidió
   - Por qué se decidió

---

## 📝 Documentación Actualizada

**Nuevos documentos:**
- `CONFIGURACION_GMAIL.md` - Guía completa de configuración de email

**Documentos actualizados:**
- `README.md` - Instrucciones completas v2.0
- `EJEMPLOS_USO.md` - Casos de uso actualizados

---

## 🎓 Tutorial Rápido

### Primera vez como Admin:

1. **Configurar email** (⚙️ Configuración)
2. **Agregar profesionales** con emails (👥 Profesionales)
3. **Esperar solicitudes** o crear usuario de prueba

### Primera vez como Usuario:

1. **Iniciar sesión** (usuario / usuario123)
2. **Solicitar cambio** (📋 Solicitar Cambio)
3. **Ver estado** (📊 Mis Solicitudes)
4. **Configurar perfil** (⚙️ Mi Perfil)

---

## 🆘 Preguntas Frecuentes

**P: ¿Puedo seguir usando la app sin configurar email?**  
R: Sí, pero no recibirás notificaciones automáticas.

**P: ¿Los usuarios normales pueden aprobar solicitudes?**  
R: No, solo pueden solicitarlas y ver su estado.

**P: ¿Se pueden editar solicitudes después de crearlas?**  
R: No directamente, pero el admin puede modificar la base de datos.

**P: ¿Cuántos usuarios puedo crear?**  
R: Ilimitados (requiere modificar código para agregar más).

**P: ¿Los emails se envían inmediatamente?**  
R: Sí, tan pronto como se confirma la decisión.

---

## 🎉 ¡Disfruta de las Nuevas Características!

La versión 2.0 convierte la aplicación en un **sistema completo de gestión de guardias** con aprobación y trazabilidad.

¿Preguntas? Revisa:
- `README.md` - Documentación completa
- `CONFIGURACION_GMAIL.md` - Configurar notificaciones
- `EJEMPLOS_USO.md` - Ejemplos prácticos

---

**Versión:** 2.0  
**Fecha:** Febrero 2026
