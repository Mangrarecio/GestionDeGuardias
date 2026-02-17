# 📚 Ejemplos de Uso - Sistema de Gestión de Guardias

Esta guía contiene ejemplos prácticos de cómo usar la aplicación en diferentes escenarios.

---

## 🎯 Caso 1: Primer Uso - Configuración Inicial

### Paso a Paso

1. **Iniciar la aplicación**
   ```bash
   streamlit run app.py
   ```

2. **Iniciar sesión**
   - Usuario: `admin`
   - Contraseña: `admin123`

3. **Agregar profesionales**

   Ve a **👥 Profesionales** > **➕ Agregar Nuevo**

   **Ejemplo 1:**
   - Nombre: `María García López`
   - DNI: `12345678A`
   - SUAP: `Jaén Norte`

   **Ejemplo 2:**
   - Nombre: `Juan Martínez Ruiz`
   - DNI: `87654321B`
   - SUAP: `Jaén Sur`

   **Ejemplo 3:**
   - Nombre: `Ana Fernández Pérez`
   - DNI: `45678912C`
   - SUAP: `Jaén Centro`

4. **Verificar**
   
   En la pestaña **📋 Lista de Profesionales**, deberías ver los 3 profesionales registrados.

---

## 🎯 Caso 2: Registrar un Cambio Simple

**Escenario:** María García necesita ceder su guardia del 15 de marzo a Juan Martínez.

### Pasos:

1. Ir a **📋 Registrar Cambio**

2. **Profesional que CEDE la guardia:**
   - Seleccionar: `María García López - 12345678A`
   - Fecha: `15/03/2026`
   - SUAP: `Jaén Norte` (se muestra automáticamente)

3. **Profesional que ACEPTA la guardia:**
   - Seleccionar: `Juan Martínez Ruiz - 87654321B`
   - Fecha: `15/03/2026`
   - SUAP: `Jaén Sur` (se muestra automáticamente)

4. **Quedando la planificación:**
   - Profesional que hace la guardia: `Juan Martínez Ruiz - 87654321B`
   - Fecha: `15/03/2026`
   - SUAP final: `Jaén Norte`

5. **Observaciones (opcional):**
   ```
   María tiene cita médica. Juan acepta cubrir la guardia.
   ```

6. Clic en **✅ Registrar Cambio de Guardia**

7. **Resultado:** ✅ Verás el mensaje de confirmación y se crearán automáticamente los backups.

---

## 🎯 Caso 3: Cambio Recíproco (Intercambio)

**Escenario:** María y Juan intercambian guardias de dos días diferentes.

### Cambio 1:
- **Día original de María (20/03):** Lo hace Juan
- **SUAP:** Jaén Norte

### Cambio 2:
- **Día original de Juan (25/03):** Lo hace María  
- **SUAP:** Jaén Sur

### Registro en el sistema:

**Primera entrada:**
1. Cede: `María García López - 12345678A`
2. Acepta: `Juan Martínez Ruiz - 87654321B`
3. Fecha: `20/03/2026`
4. SUAP: `Jaén Norte`
5. Observaciones: `Intercambio recíproco - Parte 1 de 2`

**Segunda entrada:**
1. Cede: `Juan Martínez Ruiz - 87654321B`
2. Acepta: `María García López - 12345678A`
3. Fecha: `25/03/2026`
4. SUAP: `Jaén Sur`
5. Observaciones: `Intercambio recíproco - Parte 2 de 2`

---

## 🎯 Caso 4: Consultar Cambios del Mes

**Objetivo:** Ver todos los cambios de marzo 2026

### Pasos:

1. Ir a **📊 Consultar Cambios**

2. **Configurar filtros:**
   - Fecha inicio: `01/03/2026`
   - Fecha fin: `31/03/2026`

3. Clic en **🔍 Buscar**

4. **Resultado:** Verás una tabla con:
   - Fecha de solicitud
   - Quién cede
   - Quién acepta
   - Fecha del cambio
   - SUAP
   - Estado

5. **Descargar:** Clic en **📥 Descargar Excel** para guardar el informe

---

## 🎯 Caso 5: Editar Información de un Profesional

**Escenario:** Juan Martínez ha cambiado de SUAP asignado.

### Pasos:

1. Ir a **👥 Profesionales**

2. En **📋 Lista de Profesionales**, localizar a Juan

3. Más abajo, en **✏️ Editar Profesional:**
   - Seleccionar: `Juan Martínez Ruiz - 87654321B`

4. **Modificar los datos:**
   - Nombre: `Juan Martínez Ruiz` (sin cambios)
   - DNI: `87654321B` (sin cambios)
   - SUAP: `Jaén Centro` ← **NUEVO**

5. Clic en **💾 Guardar Cambios**

6. **Resultado:** ✅ Los datos se actualizan en la base de datos y en el Excel

---

## 🎯 Caso 6: Eliminar un Profesional

**Escenario:** Ana Fernández ya no trabaja en el distrito.

### Pasos:

1. Ir a **👥 Profesionales**

2. En **✏️ Editar Profesional:**
   - Seleccionar: `Ana Fernández Pérez - 45678912C`

3. Clic en **🗑️ Eliminar Profesional**

4. **Confirmación:** El profesional se marca como inactivo

> ⚠️ **Nota:** Los profesionales no se borran completamente, solo se desactivan para mantener el historial de cambios.

---

## 🎯 Caso 7: Crear Backup Manual

**Objetivo:** Guardar una copia de seguridad antes de hacer cambios importantes.

### Pasos:

1. Ir a **⚙️ Configuración**

2. En **📦 Backup de Datos:**
   - Clic en **💾 Generar Backup Excel**

3. **Esperar** el mensaje de confirmación

4. Clic en **📥 Descargar Backup**

5. **Guardar** el archivo en tu ordenador con un nombre descriptivo:
   ```
   backup_guardias_2026-03-15.xlsx
   ```

---

## 🎯 Caso 8: Registro con Observaciones Detalladas

**Escenario:** Cambio complejo que requiere documentación adicional.

### Ejemplo de Observaciones:

```
Cambio solicitado por María García debido a:
- Asistencia a curso de formación obligatorio
- Fechas: 20-21 de marzo de 2026
- Centro: Hospital Universitario de Jaén
- Autorizado por Dr. Rodríguez (Jefe de Servicio)
- Juan Martínez acepta cubrir ambas guardias
- Se compromete a reciprocidad en abril
```

Este tipo de observaciones detalladas son muy útiles para:
- Justificar el cambio ante dirección
- Recordar compromisos futuros
- Documentar autorizaciones
- Mantener transparencia

---

## 🎯 Caso 9: Buscar Cambios de un Profesional Específico

**Objetivo:** Ver todas las guardias que ha cedido María en el año.

### Pasos:

1. Ir a **📊 Consultar Cambios**

2. **Configurar:**
   - Fecha inicio: `01/01/2026`
   - Fecha fin: `31/12/2026`

3. Clic en **🔍 Buscar**

4. **En la tabla resultante:**
   - Usar la función de búsqueda del navegador (Ctrl+F)
   - Buscar: `María García`

5. **Análisis:** Podrás ver:
   - Cuántas guardias ha cedido
   - Cuántas ha aceptado
   - Balance de intercambios

---

## 🎯 Caso 10: Estadísticas Mensuales

**Objetivo:** Analizar actividad de cambios por mes.

### Método:

Para cada mes, realizar consulta:

**Enero:**
- Fecha inicio: `01/01/2026`
- Fecha fin: `31/01/2026`
- Descargar Excel
- Anotar total de cambios

**Febrero:**
- Fecha inicio: `01/02/2026`
- Fecha fin: `29/02/2026`
- Descargar Excel
- Anotar total de cambios

Y así sucesivamente...

### Análisis en Excel:

1. Abrir los archivos descargados
2. Crear una hoja resumen
3. Usar fórmulas para contar:
   ```excel
   =CONTAR.SI(rango;"criterio")
   ```

---

## 💡 Consejos y Buenas Prácticas

### 1. Nomenclatura de Nombres

**Recomendado:**
```
María García López
Juan Martínez Ruiz
Ana Fernández Pérez
```

**Evitar:**
```
maria garcia (sin apellidos, sin mayúsculas)
JUAN MARTINEZ (todo mayúsculas)
Dr. García (incluir título)
```

### 2. Formato de DNI

**Correcto:**
```
12345678A
87654321B
```

**Evitar:**
```
12345678-A (con guión)
12.345.678-A (con puntos)
12345678a (letra minúscula)
```

### 3. Nombres de SUAP

**Mantener consistencia:**
```
Jaén Norte
Jaén Sur  
Jaén Centro
```

**No mezclar:**
```
Jaén Norte
jaen sur
JAEN CENTRO
```

### 4. Observaciones Útiles

**Buenos ejemplos:**
```
✅ "Curso formación días 20-21 marzo. Autorizado por Jefe Servicio"
✅ "Intercambio recíproco - Compensará en abril"
✅ "Urgencia familiar. Aceptado por compañero"
```

**Evitar:**
```
❌ "no puede" (muy escueto)
❌ "Cosas" (sin información)
❌ [en blanco cuando hay contexto importante]
```

### 5. Verificación Regular

**Cada semana:**
- Revisar cambios pendientes
- Verificar que no haya errores

**Cada mes:**
- Descargar backup completo
- Revisar estadísticas
- Archivar en lugar seguro

### 6. Backups

**Estrategia 3-2-1:**
- **3** copias de tus datos
- En **2** tipos de medios diferentes
- **1** copia fuera del sitio

**Ejemplo:**
1. Base de datos SQLite (en servidor)
2. Excel automático (en servidor)
3. Backup descargado (en ordenador local)
4. Backup en nube (Google Drive, OneDrive)

---

## 🆘 Errores Comunes y Soluciones

### Error: "El DNI ya existe en el sistema"

**Causa:** Intentas agregar un profesional con DNI duplicado

**Solución:**
1. Verifica que el DNI sea correcto
2. Si el profesional ya existe, edítalo en lugar de crear uno nuevo
3. Si fue eliminado, no puedes reutilizar el DNI

### Error: "Los profesionales que ceden y aceptan deben ser diferentes"

**Causa:** Seleccionaste el mismo profesional en ambos campos

**Solución:**
- Verifica que has seleccionado dos profesionales diferentes

### No aparece nada en "Consultar Cambios"

**Causa:** No hay cambios en el rango de fechas seleccionado

**Solución:**
1. Amplía el rango de fechas
2. Verifica que has registrado cambios previamente
3. Comprueba que las fechas estén en el orden correcto (inicio antes que fin)

---

## 📞 Preguntas Frecuentes

**P: ¿Puedo modificar un cambio ya registrado?**  
R: No directamente, pero puedes contactar al administrador para actualizar la base de datos.

**P: ¿Se pueden registrar cambios para el pasado?**  
R: Sí, la aplicación permite cualquier fecha.

**P: ¿Cuántos profesionales puedo registrar?**  
R: Ilimitados.

**P: ¿Los datos están seguros?**  
R: Sí, se guardan en SQLite y se crea backup automático en Excel.

**P: ¿Puedo acceder desde mi móvil?**  
R: Sí, la aplicación es responsive y funciona en todos los dispositivos.

---

## 🎓 Ejercicio Práctico

### Desafío: Registra un mes completo

**Objetivo:** Familiarizarte con la aplicación

**Tareas:**
1. Crea 5 profesionales diferentes
2. Registra 10 cambios de guardia variados
3. Incluye al menos:
   - 2 cambios simples
   - 1 intercambio recíproco (2 entradas)
   - 3 cambios con observaciones detalladas
4. Consulta los cambios por diferentes rangos de fechas
5. Edita la información de un profesional
6. Descarga un backup y ábrelo en Excel

**Tiempo estimado:** 20-30 minutos

---

**¿Tienes más dudas?** Consulta el README.md principal o la documentación de Streamlit.
