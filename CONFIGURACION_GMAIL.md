# 📧 Configuración de Email con Gmail

Esta guía te ayudará a configurar las notificaciones por email usando Gmail en el Sistema de Gestión de Guardias.

---

## 🎯 ¿Para qué sirven las notificaciones?

El sistema envía emails automáticamente en estos casos:

1. **Al administrador:** Cuando se registra una nueva solicitud de cambio
2. **A los profesionales:** Cuando una solicitud es aprobada o denegada

---

## 🔐 Configuración de Gmail (Paso a Paso)

### ⚠️ IMPORTANTE: No uses tu contraseña normal de Gmail

Gmail requiere que uses una **"Contraseña de Aplicación"** especial para aplicaciones externas. Esto es más seguro que usar tu contraseña normal.

---

### Paso 1: Activar Verificación en 2 Pasos

1. Ve a tu **cuenta de Google**: https://myaccount.google.com

2. En el menú izquierdo, haz clic en **"Seguridad"**

3. Busca la sección **"Cómo inicias sesión en Google"**

4. Haz clic en **"Verificación en 2 pasos"**

5. Sigue los pasos para activarla (necesitarás tu teléfono)

---

### Paso 2: Generar Contraseña de Aplicación

1. Una vez activada la verificación en 2 pasos, vuelve a **"Seguridad"**

2. Busca **"Contraseñas de aplicaciones"** (aparece después de activar 2 pasos)

3. Haz clic en **"Contraseñas de aplicaciones"**

4. Es posible que te pida tu contraseña de Google de nuevo

5. En **"Selecciona la app"**, elige **"Correo"**

6. En **"Selecciona el dispositivo"**, elige **"Otro (nombre personalizado)"**

7. Escribe: **"Sistema Gestión Guardias"**

8. Haz clic en **"Generar"**

9. **¡IMPORTANTE!** Aparecerá una contraseña de 16 caracteres:
   ```
   Ejemplo: abcd efgh ijkl mnop
   ```

10. **Copia esta contraseña** (la necesitarás en el siguiente paso)

⚠️ **Esta contraseña solo se muestra UNA VEZ. Si la pierdes, tendrás que generar una nueva.**

---

### Paso 3: Configurar en la Aplicación

1. Inicia sesión en la aplicación como **admin**

2. Ve al menú **"⚙️ Configuración"**

3. En **"Configuración de Email (Gmail)"**, completa:

   **Email de Gmail:**
   ```
   tu-email@gmail.com
   ```

   **Contraseña de Aplicación de Gmail:**
   ```
   abcdefghijklmnop  ← (sin espacios, todo junto)
   ```

   **Servidor SMTP:**
   ```
   smtp.gmail.com  ← (ya viene por defecto)
   ```

   **Puerto SMTP:**
   ```
   587  ← (ya viene por defecto)
   ```

4. Haz clic en **"💾 Guardar Configuración Email"**

5. El sistema enviará un **email de prueba** a tu cuenta

6. Si recibes el email: **✅ ¡Configuración exitosa!**

---

## 📝 Ejemplo Completo

### Datos de ejemplo:

```
Email de Gmail: admin.guardias@gmail.com
Contraseña de Aplicación: abcdefghijklmnop
Servidor SMTP: smtp.gmail.com
Puerto SMTP: 587
```

---

## 🆘 Solución de Problemas

### Error: "Username and Password not accepted"

**Causas posibles:**

1. **Usaste tu contraseña normal de Gmail** en lugar de la contraseña de aplicación
   - Solución: Genera una contraseña de aplicación (Paso 2)

2. **La verificación en 2 pasos no está activada**
   - Solución: Actívala (Paso 1)

3. **Copiaste mal la contraseña de aplicación**
   - Solución: Copia solo las letras/números, sin espacios
   - Ejemplo correcto: `abcdefghijklmnop`
   - Ejemplo incorrecto: `abcd efgh ijkl mnop`

---

### Error: "SMTP connection failed"

**Causas posibles:**

1. **Servidor o puerto incorrectos**
   - Solución: Usa `smtp.gmail.com` y puerto `587`

2. **Firewall bloqueando la conexión**
   - Solución: Permite conexiones salientes en el puerto 587

---

### No llegan los emails

**Verifica:**

1. **Carpeta de spam** - Gmail puede marcarlos como spam la primera vez

2. **Email configurado correctamente** en los profesionales
   - Ve a **"👥 Profesionales"** y verifica que tengan email

3. **Email del usuario** que hace la solicitud
   - Ve a **"⚙️ Mi Perfil"** y añade tu email

---

## 🔒 Seguridad

### ¿Es seguro dar mi contraseña a la aplicación?

**NO estás dando tu contraseña normal**, estás usando una **contraseña de aplicación** que:

- ✅ Solo tiene permisos para enviar emails
- ✅ Se puede revocar en cualquier momento
- ✅ No da acceso a tu cuenta completa de Google
- ✅ Es independiente de tu contraseña principal

### Revocar acceso

Si quieres dejar de usar la aplicación:

1. Ve a https://myaccount.google.com
2. **Seguridad** → **Contraseñas de aplicaciones**
3. Busca **"Sistema Gestión Guardias"**
4. Haz clic en **"Eliminar"**

---

## 📧 Formato de los Emails

### Email al Administrador (nueva solicitud):

```
Asunto: Nueva Solicitud de Cambio de Guardia - SOL-2026-0001

🏥 Nueva Solicitud de Cambio de Guardia

ID Solicitud: SOL-2026-0001
Profesional que cede: María García López
Profesional que acepta: Juan Martínez Ruiz
Fecha del cambio: 2026-03-20
SUAP: Jaén Norte
Estado: ⏳ Pendiente de aprobación

Por favor, revisa esta solicitud en el panel de administración.
```

---

### Email a Profesionales (solicitud aprobada):

```
Asunto: Solicitud SOL-2026-0001 - APROBADA

✅ Solicitud de Cambio APROBADA

ID Solicitud: SOL-2026-0001
Profesional que cede: María García López
Profesional que acepta: Juan Martínez Ruiz
Fecha del cambio: 2026-03-20
SUAP: Jaén Norte
Estado: APROBADA
Motivo: Aprobado por dirección

Esta es una notificación automática del Sistema de Gestión de Guardias.
```

---

## 🔄 Alternativas a Gmail

Si prefieres usar otro proveedor de email:

### Outlook / Hotmail

```
Servidor SMTP: smtp-mail.outlook.com
Puerto SMTP: 587
```

### Yahoo Mail

```
Servidor SMTP: smtp.mail.yahoo.com
Puerto SMTP: 587
(También requiere contraseña de aplicación)
```

### Email Corporativo

Consulta con tu departamento de IT los valores de:
- Servidor SMTP
- Puerto SMTP
- Si requiere autenticación

---

## ✅ Checklist de Configuración

Marca cada paso conforme lo completes:

- [ ] Tengo una cuenta de Gmail
- [ ] Activé la verificación en 2 pasos
- [ ] Generé una contraseña de aplicación
- [ ] Copié la contraseña de aplicación
- [ ] Configuré el email en la aplicación (⚙️ Configuración)
- [ ] Recibí el email de prueba
- [ ] Los profesionales tienen emails configurados
- [ ] Probé enviar una solicitud y llegó el email

---

## 💡 Consejos

1. **Usa un email dedicado** para el sistema (ej: `guardias.jaen@gmail.com`)

2. **Guarda la contraseña de aplicación** en un lugar seguro (gestor de contraseñas)

3. **Añade el email del sistema** a tus contactos para que no vaya a spam

4. **Revisa la carpeta spam** la primera vez que envíes un email

5. **Configura filtros** en Gmail para organizar las notificaciones

---

## 📞 Soporte

Si tienes problemas:

1. Verifica que seguiste todos los pasos correctamente
2. Revisa la sección de **"Solución de Problemas"**
3. Consulta la documentación oficial de Google: https://support.google.com/accounts/answer/185833

---

**¿Todo configurado?** ¡Ya puedes recibir notificaciones automáticas por email! 📧✅
