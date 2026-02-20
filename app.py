import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime, date
import os
from pathlib import Path
import hashlib

# Para notificaciones (se importan cuando están disponibles)
try:
    from twilio.rest import Client
    TWILIO_AVAILABLE = True
except ImportError:
    TWILIO_AVAILABLE = False

try:
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    EMAIL_AVAILABLE = True
except ImportError:
    EMAIL_AVAILABLE = False

# Configuración de la página
st.set_page_config(
    page_title="Gestión de Guardias - Distrito Sanitario Jaén",
    page_icon="🏥",
    layout="wide"
)

# Ocultar menú de Streamlit y elementos innecesarios
hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display:none;}
    </style>
    """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# Directorios y archivos
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)
DB_FILE = DATA_DIR / "guardias.db"
EXCEL_FILE = DATA_DIR / "guardias_backup.xlsx"

# Funciones de base de datos
def init_database():
    """Inicializar la base de datos"""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    # Tabla de usuarios
    c.execute('''CREATE TABLE IF NOT EXISTS usuarios
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  username TEXT UNIQUE NOT NULL,
                  password TEXT NOT NULL,
                  nombre TEXT NOT NULL,
                  email TEXT,
                  rol TEXT NOT NULL)''')
    
    # Tabla de profesionales
    c.execute('''CREATE TABLE IF NOT EXISTS profesionales
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  nombre TEXT NOT NULL,
                  dni TEXT UNIQUE NOT NULL,
                  suap TEXT NOT NULL,
                  email TEXT,
                  whatsapp TEXT,
                  activo INTEGER DEFAULT 1)''')
    
    # Tabla de cambios de guardia
    c.execute('''CREATE TABLE IF NOT EXISTS cambios_guardia
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  id_solicitud TEXT UNIQUE NOT NULL,
                  fecha_solicitud TEXT NOT NULL,
                  profesional_cede_id INTEGER NOT NULL,
                  profesional_acepta_id INTEGER NOT NULL,
                  fecha_cambio TEXT NOT NULL,
                  suap_distrito TEXT NOT NULL,
                  estado TEXT DEFAULT 'pendiente',
                  observaciones TEXT,
                  motivo_decision TEXT,
                  fecha_decision TEXT,
                  decidido_por INTEGER,
                  usuario_solicitante_id INTEGER,
                  FOREIGN KEY (profesional_cede_id) REFERENCES profesionales (id),
                  FOREIGN KEY (profesional_acepta_id) REFERENCES profesionales (id),
                  FOREIGN KEY (decidido_por) REFERENCES usuarios (id),
                  FOREIGN KEY (usuario_solicitante_id) REFERENCES usuarios (id))''')
    
    # Tabla de configuración de email
    c.execute('''CREATE TABLE IF NOT EXISTS config_email
                 (id INTEGER PRIMARY KEY,
                  email_sender TEXT,
                  email_password TEXT,
                  smtp_server TEXT DEFAULT 'smtp.gmail.com',
                  smtp_port INTEGER DEFAULT 587)''')
    
    # Tabla de configuración de WhatsApp/Twilio
    c.execute('''CREATE TABLE IF NOT EXISTS config_whatsapp
                 (id INTEGER PRIMARY KEY,
                  account_sid TEXT,
                  auth_token TEXT,
                  whatsapp_from TEXT DEFAULT 'whatsapp:+14155238886')''')
    
    # Crear usuario admin por defecto si no existe
    c.execute("SELECT * FROM usuarios WHERE username='admin'")
    if not c.fetchone():
        password_hash = hashlib.sha256("@1234#".encode()).hexdigest()
        c.execute("INSERT INTO usuarios (username, password, nombre, email, rol) VALUES (?, ?, ?, ?, ?)",
                  ("admin", password_hash, "Administrador", "admin@ejemplo.com", "admin"))
    
    # Crear usuario normal de ejemplo si no existe
    c.execute("SELECT * FROM usuarios WHERE username='usuario'")
    if not c.fetchone():
        password_hash = hashlib.sha256("usuario123".encode()).hexdigest()
        c.execute("INSERT INTO usuarios (username, password, nombre, email, rol) VALUES (?, ?, ?, ?, ?)",
                  ("usuario", password_hash, "Usuario Normal", "usuario@ejemplo.com", "usuario"))
    
    conn.commit()
    conn.close()

def hash_password(password):
    """Hash de contraseña"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_user(username, password):
    """Verificar credenciales de usuario"""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    password_hash = hash_password(password)
    c.execute("SELECT id, nombre, rol, email FROM usuarios WHERE username=? AND password=?", 
              (username, password_hash))
    result = c.fetchone()
    conn.close()
    return result

# Funciones de configuración de email
def guardar_config_email(email_sender, email_password, smtp_server='smtp.gmail.com', smtp_port=587):
    """Guardar configuración de email"""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM config_email")  # Borrar config anterior
    c.execute("INSERT INTO config_email (id, email_sender, email_password, smtp_server, smtp_port) VALUES (1, ?, ?, ?, ?)",
              (email_sender, email_password, smtp_server, smtp_port))
    conn.commit()
    conn.close()

def obtener_config_email():
    """Obtener configuración de email"""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT email_sender, email_password, smtp_server, smtp_port FROM config_email WHERE id=1")
    result = c.fetchone()
    conn.close()
    return result

def enviar_email(destinatario, asunto, mensaje_html):
    """Enviar email usando la configuración guardada"""
    config = obtener_config_email()
    
    if not config:
        return False, "No hay configuración de email. Configure el email en Ajustes."
    
    email_sender, email_password, smtp_server, smtp_port = config
    
    try:
        msg = MIMEMultipart('alternative')
        msg['From'] = email_sender
        msg['To'] = destinatario
        msg['Subject'] = asunto
        
        html_part = MIMEText(mensaje_html, 'html')
        msg.attach(html_part)
        
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(email_sender, email_password)
            server.send_message(msg)
        
        return True, "Email enviado correctamente"
    except Exception as e:
        return False, f"Error al enviar email: {str(e)}"

def generar_id_solicitud():
    """Generar ID único para solicitud"""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM cambios_guardia")
    count = c.fetchone()[0]
    conn.close()
    
    año = datetime.now().year
    numero = count + 1
    return f"SOL-{año}-{numero:04d}"

def enviar_notificacion_nueva_solicitud(id_solicitud, prof_cede_id, prof_acepta_id, fecha_cambio, suap):
    """Enviar notificación al admin cuando hay nueva solicitud"""
    try:
        # Obtener datos de profesionales
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("SELECT nombre FROM profesionales WHERE id=?", (prof_cede_id,))
        prof_cede = c.fetchone()[0]
        c.execute("SELECT nombre FROM profesionales WHERE id=?", (prof_acepta_id,))
        prof_acepta = c.fetchone()[0]
        
        # Obtener email del admin
        c.execute("SELECT email FROM usuarios WHERE rol='admin' LIMIT 1")
        admin_email = c.fetchone()
        conn.close()
        
        if not admin_email or not admin_email[0]:
            return
        
        asunto = f"Nueva Solicitud de Cambio de Guardia - {id_solicitud}"
        mensaje = f"""
        <html>
        <body style="font-family: Arial, sans-serif;">
            <h2 style="color: #0066cc;">🏥 Nueva Solicitud de Cambio de Guardia</h2>
            <div style="background-color: #f0f2f6; padding: 20px; border-radius: 5px;">
                <p><strong>ID Solicitud:</strong> {id_solicitud}</p>
                <p><strong>Profesional que cede:</strong> {prof_cede}</p>
                <p><strong>Profesional que acepta:</strong> {prof_acepta}</p>
                <p><strong>Fecha del cambio:</strong> {fecha_cambio}</p>
                <p><strong>SUAP:</strong> {suap}</p>
                <p><strong>Estado:</strong> ⏳ Pendiente de aprobación</p>
            </div>
            <p style="margin-top: 20px;">Por favor, revisa esta solicitud en el panel de administración.</p>
        </body>
        </html>
        """
        
        enviar_email(admin_email[0], asunto, mensaje)
    except Exception as e:
        print(f"Error enviando notificación: {e}")

def enviar_notificacion_decision(id_solicitud, estado, motivo=""):
    """Enviar notificación cuando se toma una decisión"""
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        
        # Obtener datos de la solicitud
        c.execute("""
            SELECT cg.id_solicitud, cg.fecha_cambio, cg.suap_distrito,
                   p1.nombre as cede, p1.email as email_cede,
                   p2.nombre as acepta, p2.email as email_acepta,
                   u.nombre as solicitante, u.email as email_solicitante
            FROM cambios_guardia cg
            JOIN profesionales p1 ON cg.profesional_cede_id = p1.id
            JOIN profesionales p2 ON cg.profesional_acepta_id = p2.id
            LEFT JOIN usuarios u ON cg.usuario_solicitante_id = u.id
            WHERE cg.id_solicitud = ?
        """, (id_solicitud,))
        
        datos = c.fetchone()
        conn.close()
        
        if not datos:
            return
        
        id_sol, fecha_cambio, suap, cede, email_cede, acepta, email_acepta, solicitante, email_solicitante = datos
        
        # Determinar color y emoji según estado
        if estado == "aprobada":
            color = "#28a745"
            emoji = "✅"
            estado_texto = "APROBADA"
        else:
            color = "#dc3545"
            emoji = "❌"
            estado_texto = "DENEGADA"
        
        asunto = f"Solicitud {id_solicitud} - {estado_texto}"
        mensaje = f"""
        <html>
        <body style="font-family: Arial, sans-serif;">
            <h2 style="color: {color};">{emoji} Solicitud de Cambio {estado_texto}</h2>
            <div style="background-color: #f0f2f6; padding: 20px; border-radius: 5px;">
                <p><strong>ID Solicitud:</strong> {id_solicitud}</p>
                <p><strong>Profesional que cede:</strong> {cede}</p>
                <p><strong>Profesional que acepta:</strong> {acepta}</p>
                <p><strong>Fecha del cambio:</strong> {fecha_cambio}</p>
                <p><strong>SUAP:</strong> {suap}</p>
                <p><strong>Estado:</strong> <span style="color: {color}; font-weight: bold;">{estado_texto}</span></p>
                {f'<p><strong>Motivo:</strong> {motivo}</p>' if motivo else ''}
            </div>
            <p style="margin-top: 20px; color: #666;">Esta es una notificación automática del Sistema de Gestión de Guardias.</p>
        </body>
        </html>
        """
        
        # Enviar a los profesionales involucrados
        emails_destino = []
        if email_cede:
            emails_destino.append(email_cede)
        if email_acepta:
            emails_destino.append(email_acepta)
        if email_solicitante and email_solicitante not in emails_destino:
            emails_destino.append(email_solicitante)
        
        for email in emails_destino:
            enviar_email(email, asunto, mensaje)
            
    except Exception as e:
        print(f"Error enviando notificación de decisión: {e}")

# Funciones de profesionales
def agregar_profesional(nombre, dni, suap, email=""):
    """Agregar nuevo profesional"""
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("INSERT INTO profesionales (nombre, dni, suap, email) VALUES (?, ?, ?, ?)",
                  (nombre, dni.upper(), suap, email))
        conn.commit()
        conn.close()
        backup_to_excel()
        return True, "Profesional agregado exitosamente"
    except sqlite3.IntegrityError:
        return False, "El DNI ya existe en el sistema"
    except Exception as e:
        return False, f"Error: {str(e)}"

def obtener_profesionales(activos_solo=True):
    """Obtener lista de profesionales"""
    conn = sqlite3.connect(DB_FILE)
    query = "SELECT id, nombre, dni, suap, email FROM profesionales"
    if activos_solo:
        query += " WHERE activo=1"
    query += " ORDER BY nombre"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def actualizar_profesional(id_prof, nombre, dni, suap, email=""):
    """Actualizar datos de profesional"""
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("UPDATE profesionales SET nombre=?, dni=?, suap=?, email=? WHERE id=?",
                  (nombre, dni.upper(), suap, email, id_prof))
        conn.commit()
        conn.close()
        backup_to_excel()
        return True, "Profesional actualizado exitosamente"
    except Exception as e:
        return False, f"Error: {str(e)}"

def eliminar_profesional(id_prof):
    """Eliminar (desactivar) profesional"""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("UPDATE profesionales SET activo=0 WHERE id=?", (id_prof,))
    conn.commit()
    conn.close()
    backup_to_excel()

# Funciones de cambios de guardia
def registrar_cambio_guardia(prof_cede_id, prof_acepta_id, fecha_cambio, suap_distrito, usuario_id, observaciones=""):
    """Registrar un cambio de guardia"""
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        
        id_solicitud = generar_id_solicitud()
        fecha_solicitud = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Verificar si el usuario es admin
        c.execute("SELECT rol FROM usuarios WHERE id=?", (usuario_id,))
        rol_usuario = c.fetchone()[0]
        
        # Si es admin, auto-aprobar. Si es usuario, dejar pendiente
        if rol_usuario == "admin":
            estado_inicial = "aprobada"
            fecha_decision = fecha_solicitud
            decidido_por = usuario_id
            motivo_decision = "Auto-aprobado por administrador"
        else:
            estado_inicial = "pendiente"
            fecha_decision = None
            decidido_por = None
            motivo_decision = None
        
        c.execute("""INSERT INTO cambios_guardia 
                     (id_solicitud, fecha_solicitud, profesional_cede_id, profesional_acepta_id, 
                      fecha_cambio, suap_distrito, observaciones, usuario_solicitante_id, estado,
                      fecha_decision, decidido_por, motivo_decision)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                  (id_solicitud, fecha_solicitud, prof_cede_id, prof_acepta_id, fecha_cambio, 
                   suap_distrito, observaciones, usuario_id, estado_inicial, fecha_decision,
                   decidido_por, motivo_decision))
        conn.commit()
        conn.close()
        backup_to_excel()
        
        # Solo enviar email al admin si es una solicitud de usuario normal
        if rol_usuario != "admin":
            enviar_notificacion_nueva_solicitud(id_solicitud, prof_cede_id, prof_acepta_id, fecha_cambio, suap_distrito)
        
        return True, f"Solicitud registrada exitosamente con ID: {id_solicitud}", id_solicitud
    except Exception as e:
        return False, f"Error: {str(e)}", None

def obtener_cambios_guardia(fecha_inicio=None, fecha_fin=None, estado=None, usuario_id=None):
    """Obtener cambios de guardia con filtros opcionales"""
    conn = sqlite3.connect(DB_FILE)
    
    query = """
    SELECT 
        cg.id,
        cg.id_solicitud,
        cg.fecha_solicitud,
        p1.nombre as cede_guardia,
        p1.dni as dni_cede,
        p2.nombre as acepta_guardia,
        p2.dni as dni_acepta,
        cg.fecha_cambio,
        cg.suap_distrito,
        cg.estado,
        cg.observaciones,
        cg.motivo_decision,
        cg.fecha_decision,
        u.nombre as decidido_por
    FROM cambios_guardia cg
    JOIN profesionales p1 ON cg.profesional_cede_id = p1.id
    JOIN profesionales p2 ON cg.profesional_acepta_id = p2.id
    LEFT JOIN usuarios u ON cg.decidido_por = u.id
    """
    
    conditions = []
    params = []
    
    if fecha_inicio:
        conditions.append("cg.fecha_cambio >= ?")
        params.append(fecha_inicio)
    
    if fecha_fin:
        conditions.append("cg.fecha_cambio <= ?")
        params.append(fecha_fin)
    
    if estado:
        conditions.append("cg.estado = ?")
        params.append(estado)
    
    if usuario_id:
        conditions.append("cg.usuario_solicitante_id = ?")
        params.append(usuario_id)
    
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    
    query += " ORDER BY cg.fecha_solicitud DESC"
    
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df

def actualizar_estado_cambio(id_solicitud, nuevo_estado, admin_id, motivo=""):
    """Actualizar estado de un cambio de guardia"""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    fecha_decision = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("UPDATE cambios_guardia SET estado=?, motivo_decision=?, fecha_decision=?, decidido_por=? WHERE id_solicitud=?", 
              (nuevo_estado, motivo, fecha_decision, admin_id, id_solicitud))
    conn.commit()
    conn.close()
    backup_to_excel()
    
    # Enviar notificación por email
    enviar_notificacion_decision(id_solicitud, nuevo_estado, motivo)

def backup_to_excel():
    """Crear backup en Excel"""
    try:
        with pd.ExcelWriter(EXCEL_FILE, engine='openpyxl') as writer:
            # Profesionales
            df_prof = obtener_profesionales(activos_solo=False)
            df_prof.to_excel(writer, sheet_name='Profesionales', index=False)
            
            # Cambios de guardia
            df_cambios = obtener_cambios_guardia()
            df_cambios.to_excel(writer, sheet_name='Cambios_Guardia', index=False)
    except Exception as e:
        st.error(f"Error al crear backup: {str(e)}")

# Interfaz de login
def login_page():
    """Página de login"""
    st.title("🏥 Sistema de Gestión de Guardias")
    st.subheader("Distrito Sanitario Jaén/Jaén Sur")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("### Iniciar Sesión")
        username = st.text_input("Usuario")
        password = st.text_input("Contraseña", type="password")
        
        if st.button("Entrar", use_container_width=True):
            if username and password:
                user_data = verify_user(username, password)
                if user_data:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user_data[0]
                    st.session_state.user_name = user_data[1]
                    st.session_state.user_role = user_data[2]
                    st.session_state.user_email = user_data[3] if len(user_data) > 3 else ""
                    st.rerun()
                else:
                    st.error("Usuario o contraseña incorrectos")
            else:
                st.warning("Por favor, ingrese usuario y contraseña")
        
        st.markdown("---")
        st.info("👤 **Usuario Normal:**\n\nUsuario: `usuario`\n\nContraseña: `usuario123`")
        st.caption("ℹ️ Si eres administrador, usa tus credenciales privadas")

# Página principal
def main_page():
    """Página principal de la aplicación"""
    
    # Sidebar
    with st.sidebar:
        st.title(f"👋 {st.session_state.user_name}")
        st.markdown(f"**Rol:** {st.session_state.user_role}")
        st.markdown("---")
        
        # Menú diferenciado según rol
        if st.session_state.user_role == "admin":
            menu = st.radio(
                "Menú",
                ["📋 Registrar Cambio", "👥 Profesionales", "📊 Consultar Cambios", 
                 "🔔 Panel Admin", "⚙️ Configuración"],
                label_visibility="collapsed"
            )
        else:
            menu = st.radio(
                "Menú",
                ["📋 Solicitar Cambio", "📊 Mis Solicitudes", "⚙️ Mi Perfil"],
                label_visibility="collapsed"
            )
        
        st.markdown("---")
        if st.button("🚪 Cerrar Sesión", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
    
    # Contenido principal
    if menu == "📋 Registrar Cambio" or menu == "📋 Solicitar Cambio":
        registrar_cambio_page()
    elif menu == "👥 Profesionales":
        profesionales_page()
    elif menu == "📊 Consultar Cambios":
        consultar_cambios_page()
    elif menu == "📊 Mis Solicitudes":
        mis_solicitudes_page()
    elif menu == "🔔 Panel Admin":
        panel_admin_page()
    elif menu == "⚙️ Configuración":
        configuracion_page()
    elif menu == "⚙️ Mi Perfil":
        mi_perfil_page()

def registrar_cambio_page():
    """Página para registrar cambios de guardia"""
    
    # Determinar si es admin o usuario
    es_admin = st.session_state.user_role == "admin"
    titulo = "📋 Registrar Cambio de Guardia" if es_admin else "📋 Solicitar Cambio de Guardia"
    
    st.title(titulo)
    
    st.markdown("""
    Esta aplicación permite registrar los cambios de guardia entre profesionales.
    Complete todos los campos desplegables según corresponda.
    """)
    
    profesionales = obtener_profesionales()
    
    if len(profesionales) < 2:
        st.warning("⚠️ Necesita al menos 2 profesionales registrados para realizar un cambio de guardia.")
        st.info("Por favor, contacte al administrador para agregar profesionales.")
        return
    
    st.markdown("### Datos del Cambio")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Profesional que CEDE la guardia")
        prof_cede_opciones = [f"{row['nombre']} - {row['dni']}" for _, row in profesionales.iterrows()]
        prof_cede_sel = st.selectbox("Listado de profesionales con DNI", prof_cede_opciones, key="cede")
        
        fecha_cede = st.date_input("Fechas de todo el año", key="fecha_cede", value=date.today())
        
        st.markdown("#### En el SUAP:")
        prof_cede_idx = prof_cede_opciones.index(prof_cede_sel)
        suap_cede = profesionales.iloc[prof_cede_idx]['suap']
        st.text_input("SUAP de distrito", value=suap_cede, disabled=True, key="suap_cede_display")
    
    with col2:
        st.markdown("#### Profesional que ACEPTA la guardia")
        prof_acepta_opciones = [f"{row['nombre']} - {row['dni']}" for _, row in profesionales.iterrows()]
        prof_acepta_sel = st.selectbox("Listado de profesionales con DNI", prof_acepta_opciones, key="acepta")
        
        fecha_acepta = st.date_input("Fechas de todo el año", key="fecha_acepta", value=date.today())
        
        st.markdown("#### En el SUAP:")
        prof_acepta_idx = prof_acepta_opciones.index(prof_acepta_sel)
        suap_acepta = profesionales.iloc[prof_acepta_idx]['suap']
        st.text_input("SUAP de distrito", value=suap_acepta, disabled=True, key="suap_acepta_display")
    
    st.markdown("---")
    st.markdown("### Quedando la planificación:")
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown("#### Profesional que hace la guardia el día:")
        prof_hace_opciones = prof_cede_opciones.copy()
        prof_hace_sel = st.selectbox("Listado de profesionales con DNI", prof_hace_opciones, key="hace")
        fecha_hace = st.date_input("Fechas de todo el año", key="fecha_hace", value=date.today())
    
    with col4:
        st.markdown("#### En el SUAP:")
        suap_final = st.selectbox("SUAP de distrito", list(set([row['suap'] for _, row in profesionales.iterrows()])), key="suap_final")
    
    st.markdown("---")
    observaciones = st.text_area("📝 Observaciones (opcional)", 
                                 placeholder="Puede añadir comentarios adicionales...")
    
    st.markdown("---")
    
    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
    
    texto_boton = "✅ Registrar Cambio de Guardia" if es_admin else "📨 Solicitar Cambio de Guardia"
    
    with col_btn2:
        if st.button(texto_boton, use_container_width=True, type="primary"):
            # Validaciones
            if prof_cede_sel == prof_acepta_sel:
                st.error("❌ Los profesionales que ceden y aceptan deben ser diferentes")
            else:
                # Obtener IDs
                prof_cede_id = profesionales.iloc[prof_cede_idx]['id']
                prof_acepta_id = profesionales.iloc[prof_acepta_idx]['id']
                
                # Registrar
                success, message, id_solicitud = registrar_cambio_guardia(
                    prof_cede_id,
                    prof_acepta_id,
                    fecha_hace.strftime("%Y-%m-%d"),
                    suap_final,
                    st.session_state.user_id,
                    observaciones
                )
                
                if success:
                    st.success(f"✅ {message}")
                    st.balloons()
                    
                    # Mostrar información adicional
                    if not es_admin:
                        st.info(f"""
                        **Su solicitud ha sido enviada al administrador para su aprobación.**
                        
                        Puede consultar el estado de su solicitud en el menú **'📊 Mis Solicitudes'**
                        
                        Recibirá una notificación por email cuando se tome una decisión.
                        """)
                    else:
                        st.info(f"""
                        **El cambio ha sido registrado y aprobado automáticamente.**
                        
                        Como administrador, sus cambios no requieren aprobación adicional.
                        
                        Puede consultar todos los cambios en **'📊 Consultar Cambios'**
                        """)
                else:
                    st.error(f"❌ {message}")

def profesionales_page():
    """Página de gestión de profesionales"""
    st.title("👥 Gestión de Profesionales")
    
    tab1, tab2 = st.tabs(["📋 Lista de Profesionales", "➕ Agregar Nuevo"])
    
    with tab1:
        st.subheader("Profesionales Registrados")
        profesionales = obtener_profesionales()
        
        if len(profesionales) > 0:
            # Mostrar tabla
            st.dataframe(
                profesionales[['nombre', 'dni', 'suap', 'email']],
                use_container_width=True,
                hide_index=True,
                column_config={
                    "nombre": "Nombre Completo",
                    "dni": "DNI",
                    "suap": "SUAP Asignado",
                    "email": "Email"
                }
            )
            
            st.markdown(f"**Total:** {len(profesionales)} profesionales")
            
            # Opción de editar/eliminar
            st.markdown("---")
            st.subheader("✏️ Editar Profesional")
            
            prof_opciones = [f"{row['nombre']} - {row['dni']}" for _, row in profesionales.iterrows()]
            prof_sel = st.selectbox("Seleccione profesional", prof_opciones)
            
            if prof_sel:
                prof_idx = prof_opciones.index(prof_sel)
                prof_data = profesionales.iloc[prof_idx]
                
                col1, col2 = st.columns(2)
                
                with col1:
                    nuevo_nombre = st.text_input("Nombre", value=prof_data['nombre'])
                    nuevo_dni = st.text_input("DNI", value=prof_data['dni'])
                    nuevo_suap = st.text_input("SUAP", value=prof_data['suap'])
                    nuevo_email = st.text_input("Email", value=prof_data['email'] if prof_data['email'] else "")
                
                with col2:
                    st.markdown("### Acciones")
                    if st.button("💾 Guardar Cambios", use_container_width=True):
                        success, message = actualizar_profesional(
                            prof_data['id'], nuevo_nombre, nuevo_dni, nuevo_suap, nuevo_email
                        )
                        if success:
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)
                    
                    if st.button("🗑️ Eliminar Profesional", use_container_width=True, type="secondary"):
                        eliminar_profesional(prof_data['id'])
                        st.success("Profesional eliminado")
                        st.rerun()
        else:
            st.info("No hay profesionales registrados aún")
    
    with tab2:
        st.subheader("Agregar Nuevo Profesional")
        
        st.info("""
        💡 **Importante:** Si quieres que los profesionales reciban notificaciones por email:
        1. Configura Gmail en **⚙️ Configuración** (solo admin)
        2. Agrega el email del profesional aquí abajo
        """)
        
        with st.form("form_nuevo_profesional", clear_on_submit=True):
            nombre = st.text_input("Nombre Completo *")
            dni = st.text_input("DNI *")
            suap = st.text_input("SUAP Asignado *")
            email = st.text_input("Email (opcional)", placeholder="ejemplo@gmail.com")
            
            submitted = st.form_submit_button("➕ Agregar Profesional", use_container_width=True)
            
            if submitted:
                if nombre and dni and suap:
                    success, message = agregar_profesional(nombre, dni, suap, email)
                    if success:
                        st.success(message)
                        st.info("✨ Formulario limpio. Puede agregar otro profesional.")
                        import time
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(message)
                else:
                    st.error("Por favor, complete todos los campos obligatorios (*)")

def consultar_cambios_page():
    """Página de consulta de cambios"""
    st.title("📊 Consultar Cambios de Guardia")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fecha_inicio = st.date_input("Fecha inicio", value=date(date.today().year, 1, 1))
    
    with col2:
        fecha_fin = st.date_input("Fecha fin", value=date.today())
    
    with col3:
        st.markdown("##")
        if st.button("🔍 Buscar", use_container_width=True):
            st.session_state.buscar_cambios = True
    
    if 'buscar_cambios' in st.session_state and st.session_state.buscar_cambios:
        cambios = obtener_cambios_guardia(
            fecha_inicio.strftime("%Y-%m-%d"),
            fecha_fin.strftime("%Y-%m-%d")
        )
        
        if len(cambios) > 0:
            st.markdown(f"### Resultados: {len(cambios)} cambios encontrados")
            
            # Mostrar tabla
            st.dataframe(
                cambios[['id_solicitud', 'fecha_solicitud', 'cede_guardia', 'acepta_guardia', 
                        'fecha_cambio', 'suap_distrito', 'estado']],
                use_container_width=True,
                hide_index=True,
                column_config={
                    "id_solicitud": "ID Solicitud",
                    "fecha_solicitud": "Fecha Solicitud",
                    "cede_guardia": "Cede Guardia",
                    "acepta_guardia": "Acepta Guardia",
                    "fecha_cambio": "Fecha Cambio",
                    "suap_distrito": "SUAP",
                    "estado": "Estado"
                }
            )
            
            # Descargar Excel
            st.download_button(
                label="📥 Descargar Excel",
                data=pd.DataFrame(cambios).to_csv(index=False).encode('utf-8'),
                file_name=f"cambios_guardia_{fecha_inicio}_{fecha_fin}.csv",
                mime="text/csv"
            )
        else:
            st.info("No se encontraron cambios en el período seleccionado")

def panel_admin_page():
    """Panel de administración para aprobar/denegar solicitudes"""
    st.title("🔔 Panel de Administración")
    
    # Verificar que sea admin
    if st.session_state.user_role != "admin":
        st.error("⛔ Acceso denegado. Esta sección es solo para administradores.")
        return
    
    st.markdown("### Solicitudes Pendientes de Aprobación")
    
    # Obtener solicitudes pendientes
    solicitudes_pendientes = obtener_cambios_guardia(estado='pendiente')
    
    if len(solicitudes_pendientes) > 0:
        st.info(f"📋 Hay **{len(solicitudes_pendientes)}** solicitudes pendientes")
        
        # Mostrar tabla de pendientes
        st.dataframe(
            solicitudes_pendientes[['id_solicitud', 'fecha_solicitud', 'cede_guardia', 
                                   'acepta_guardia', 'fecha_cambio', 'suap_distrito']],
            use_container_width=True,
            hide_index=True,
            column_config={
                "id_solicitud": "ID",
                "fecha_solicitud": "Fecha Solicitud",
                "cede_guardia": "Cede",
                "acepta_guardia": "Acepta",
                "fecha_cambio": "Fecha Cambio",
                "suap_distrito": "SUAP"
            }
        )
        
        st.markdown("---")
        st.markdown("### 📝 Procesar Solicitud")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Selector de solicitud por ID
            ids_pendientes = solicitudes_pendientes['id_solicitud'].tolist()
            id_seleccionado = st.selectbox("Seleccione ID de Solicitud", ids_pendientes)
            
            # Mostrar detalles de la solicitud seleccionada
            if id_seleccionado:
                solicitud = solicitudes_pendientes[solicitudes_pendientes['id_solicitud'] == id_seleccionado].iloc[0]
                
                st.markdown("#### Detalles de la Solicitud:")
                col_det1, col_det2 = st.columns(2)
                
                with col_det1:
                    st.info(f"""
                    **ID:** {solicitud['id_solicitud']}  
                    **Fecha Solicitud:** {solicitud['fecha_solicitud']}  
                    **Cede Guardia:** {solicitud['cede_guardia']}  
                    **Acepta Guardia:** {solicitud['acepta_guardia']}
                    """)
                
                with col_det2:
                    st.info(f"""
                    **Fecha Cambio:** {solicitud['fecha_cambio']}  
                    **SUAP:** {solicitud['suap_distrito']}  
                    **Observaciones:** {solicitud['observaciones'] if solicitud['observaciones'] else 'Sin observaciones'}
                    """)
        
        with col2:
            st.markdown("#### Decisión:")
            decision = st.radio("", ["✅ Aprobar", "❌ Denegar"], key="decision_radio")
            
            motivo = st.text_area("Motivo/Comentario (opcional)", 
                                 placeholder="Añada un comentario sobre su decisión...")
        
        st.markdown("---")
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
        
        with col_btn2:
            if st.button("📩 Confirmar Decisión y Enviar Email", use_container_width=True, type="primary"):
                estado_nuevo = "aprobada" if decision == "✅ Aprobar" else "denegada"
                
                actualizar_estado_cambio(
                    id_seleccionado,
                    estado_nuevo,
                    st.session_state.user_id,
                    motivo
                )
                
                emoji = "✅" if decision == "✅ Aprobar" else "❌"
                st.success(f"{emoji} Decisión registrada exitosamente")
                
                # Verificar si hay configuración de email
                config_email = obtener_config_email()
                if config_email and config_email[0]:
                    st.info("📧 Notificación enviada por email a los profesionales involucrados")
                else:
                    st.warning("""
                    ⚠️ **Notificación por email NO enviada**
                    
                    Para enviar emails automáticos:
                    1. Ve a ⚙️ Configuración
                    2. Configura tu cuenta de Gmail
                    3. Lee la guía: CONFIGURACION_GMAIL.md
                    
                    Los profesionales deben tener emails configurados en su perfil.
                    """)
                
                st.balloons()
                import time
                time.sleep(2)
                st.rerun()
    else:
        st.success("✅ No hay solicitudes pendientes de aprobación")
    
    # Historial de decisiones
    st.markdown("---")
    st.markdown("### 📜 Historial de Decisiones Recientes")
    
    # Obtener últimas 10 decisiones (aprobadas y denegadas)
    conn = sqlite3.connect(DB_FILE)
    query = """
    SELECT id_solicitud, fecha_solicitud, cede_guardia, acepta_guardia, 
           fecha_cambio, estado, motivo_decision, fecha_decision, decidido_por
    FROM (
        SELECT cg.id_solicitud, cg.fecha_solicitud, p1.nombre as cede_guardia,
               p2.nombre as acepta_guardia, cg.fecha_cambio, cg.estado,
               cg.motivo_decision, cg.fecha_decision, u.nombre as decidido_por
        FROM cambios_guardia cg
        JOIN profesionales p1 ON cg.profesional_cede_id = p1.id
        JOIN profesionales p2 ON cg.profesional_acepta_id = p2.id
        LEFT JOIN usuarios u ON cg.decidido_por = u.id
        WHERE cg.estado IN ('aprobada', 'denegada')
        ORDER BY cg.fecha_decision DESC
        LIMIT 10
    )
    """
    historial = pd.read_sql_query(query, conn)
    conn.close()
    
    if len(historial) > 0:
        st.dataframe(
            historial,
            use_container_width=True,
            hide_index=True,
            column_config={
                "id_solicitud": "ID",
                "fecha_solicitud": "F. Solicitud",
                "cede_guardia": "Cede",
                "acepta_guardia": "Acepta",
                "fecha_cambio": "F. Cambio",
                "estado": "Estado",
                "motivo_decision": "Motivo",
                "fecha_decision": "F. Decisión",
                "decidido_por": "Decidido por"
            }
        )

def mis_solicitudes_page():
    """Página para que usuarios vean sus solicitudes"""
    st.title("📊 Mis Solicitudes")
    
    # Obtener solicitudes del usuario actual
    mis_solicitudes = obtener_cambios_guardia(usuario_id=st.session_state.user_id)
    
    if len(mis_solicitudes) > 0:
        # Separar por estado
        pendientes = mis_solicitudes[mis_solicitudes['estado'] == 'pendiente']
        aprobadas = mis_solicitudes[mis_solicitudes['estado'] == 'aprobada']
        denegadas = mis_solicitudes[mis_solicitudes['estado'] == 'denegada']
        
        # Métricas
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("⏳ Pendientes", len(pendientes))
        with col2:
            st.metric("✅ Aprobadas", len(aprobadas))
        with col3:
            st.metric("❌ Denegadas", len(denegadas))
        
        st.markdown("---")
        
        # Tabs por estado
        tab1, tab2, tab3 = st.tabs(["⏳ Pendientes", "✅ Aprobadas", "❌ Denegadas"])
        
        with tab1:
            if len(pendientes) > 0:
                st.dataframe(
                    pendientes[['id_solicitud', 'fecha_solicitud', 'cede_guardia', 
                               'acepta_guardia', 'fecha_cambio', 'suap_distrito']],
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info("No tienes solicitudes pendientes")
        
        with tab2:
            if len(aprobadas) > 0:
                st.dataframe(
                    aprobadas[['id_solicitud', 'fecha_solicitud', 'cede_guardia', 
                              'acepta_guardia', 'fecha_cambio', 'suap_distrito', 
                              'motivo_decision', 'fecha_decision']],
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info("No tienes solicitudes aprobadas")
        
        with tab3:
            if len(denegadas) > 0:
                st.dataframe(
                    denegadas[['id_solicitud', 'fecha_solicitud', 'cede_guardia', 
                              'acepta_guardia', 'fecha_cambio', 'suap_distrito', 
                              'motivo_decision', 'fecha_decision']],
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info("No tienes solicitudes denegadas")
    else:
        st.info("📭 Aún no has realizado ninguna solicitud de cambio de guardia")

def mi_perfil_page():
    """Página de perfil del usuario"""
    st.title("⚙️ Mi Perfil")
    
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT username, nombre, email FROM usuarios WHERE id=?", 
              (st.session_state.user_id,))
    user_data = c.fetchone()
    conn.close()
    
    if user_data:
        username, nombre, email = user_data
        
        st.markdown("### Información Personal")
        
        with st.form("form_perfil"):
            st.text_input("Usuario", value=username, disabled=True)
            nuevo_nombre = st.text_input("Nombre", value=nombre)
            nuevo_email = st.text_input("Email", value=email if email else "")
            
            st.markdown("### Cambiar Contraseña")
            nueva_password = st.text_input("Nueva Contraseña (dejar en blanco para no cambiar)", type="password")
            confirmar_password = st.text_input("Confirmar Contraseña", type="password")
            
            submitted = st.form_submit_button("💾 Guardar Cambios", use_container_width=True)
            
            if submitted:
                # Actualizar nombre y email
                conn = sqlite3.connect(DB_FILE)
                c = conn.cursor()
                
                if nueva_password:
                    if nueva_password == confirmar_password:
                        password_hash = hash_password(nueva_password)
                        c.execute("UPDATE usuarios SET nombre=?, email=?, password=? WHERE id=?",
                                (nuevo_nombre, nuevo_email, password_hash, st.session_state.user_id))
                        st.success("✅ Perfil y contraseña actualizados")
                    else:
                        st.error("❌ Las contraseñas no coinciden")
                else:
                    c.execute("UPDATE usuarios SET nombre=?, email=? WHERE id=?",
                            (nuevo_nombre, nuevo_email, st.session_state.user_id))
                    st.success("✅ Perfil actualizado")
                
                conn.commit()
                conn.close()
                st.rerun()

def consultar_cambios_page():
    """Página de consulta de cambios"""
    st.title("📊 Consultar Cambios de Guardia")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fecha_inicio = st.date_input("Fecha inicio", value=date(date.today().year, 1, 1))
    
    with col2:
        fecha_fin = st.date_input("Fecha fin", value=date.today())
    
    with col3:
        st.markdown("##")
        if st.button("🔍 Buscar", use_container_width=True):
            st.session_state.buscar_cambios = True
    
    if 'buscar_cambios' in st.session_state and st.session_state.buscar_cambios:
        cambios = obtener_cambios_guardia(
            fecha_inicio.strftime("%Y-%m-%d"),
            fecha_fin.strftime("%Y-%m-%d")
        )
        
        if len(cambios) > 0:
            st.markdown(f"### Resultados: {len(cambios)} cambios encontrados")
            
            # Mostrar tabla
            st.dataframe(
                cambios[['fecha_solicitud', 'cede_guardia', 'acepta_guardia', 
                        'fecha_cambio', 'suap_distrito', 'estado']],
                use_container_width=True,
                hide_index=True,
                column_config={
                    "fecha_solicitud": "Fecha Solicitud",
                    "cede_guardia": "Cede Guardia",
                    "acepta_guardia": "Acepta Guardia",
                    "fecha_cambio": "Fecha Cambio",
                    "suap_distrito": "SUAP",
                    "estado": "Estado"
                }
            )
            
            # Descargar Excel
            st.download_button(
                label="📥 Descargar Excel",
                data=pd.DataFrame(cambios).to_csv(index=False).encode('utf-8'),
                file_name=f"cambios_guardia_{fecha_inicio}_{fecha_fin}.csv",
                mime="text/csv"
            )
        else:
            st.info("No se encontraron cambios en el período seleccionado")

def configuracion_page():
    """Página de configuración"""
    st.title("⚙️ Configuración")
    
    # Solo admins pueden configurar email
    if st.session_state.user_role == "admin":
        
        # Sección para cambiar contraseña de admin
        st.subheader("🔐 Cambiar Mi Contraseña (Administrador)")
        
        with st.form("form_cambiar_password_admin"):
            password_actual = st.text_input("Contraseña Actual", type="password")
            password_nueva = st.text_input("Nueva Contraseña", type="password")
            password_confirmar = st.text_input("Confirmar Nueva Contraseña", type="password")
            
            submitted_pass = st.form_submit_button("🔒 Cambiar Contraseña", use_container_width=True)
            
            if submitted_pass:
                if not password_actual or not password_nueva or not password_confirmar:
                    st.error("Por favor complete todos los campos")
                elif password_nueva != password_confirmar:
                    st.error("Las contraseñas nuevas no coinciden")
                elif len(password_nueva) < 6:
                    st.error("La contraseña debe tener al menos 6 caracteres")
                else:
                    # Verificar contraseña actual
                    password_hash_actual = hash_password(password_actual)
                    conn = sqlite3.connect(DB_FILE)
                    c = conn.cursor()
                    c.execute("SELECT id FROM usuarios WHERE id=? AND password=?", 
                             (st.session_state.user_id, password_hash_actual))
                    if c.fetchone():
                        # Cambiar contraseña
                        password_hash_nueva = hash_password(password_nueva)
                        c.execute("UPDATE usuarios SET password=? WHERE id=?",
                                 (password_hash_nueva, st.session_state.user_id))
                        conn.commit()
                        conn.close()
                        st.success("✅ Contraseña cambiada exitosamente. Por favor, inicie sesión nuevamente.")
                        st.info("Cerrando sesión en 3 segundos...")
                        import time
                        time.sleep(3)
                        for key in list(st.session_state.keys()):
                            del st.session_state[key]
                        st.rerun()
                    else:
                        conn.close()
                        st.error("❌ Contraseña actual incorrecta")
        
        st.markdown("---")
        
        st.subheader("📧 Configuración de Email (Gmail)")
        
        st.info("""
        **Importante:** Para usar Gmail necesitas una "Contraseña de Aplicación":
        1. Ve a tu cuenta de Google → Seguridad
        2. Activa la verificación en 2 pasos
        3. Genera una "Contraseña de aplicación"
        4. Usa esa contraseña aquí (no tu contraseña normal de Gmail)
        
        [📖 Guía completa](https://support.google.com/accounts/answer/185833)
        """)
        
        config_actual = obtener_config_email()
        
        with st.form("form_config_email"):
            email_sender = st.text_input(
                "Email de Gmail", 
                value=config_actual[0] if config_actual else "",
                placeholder="tu-email@gmail.com"
            )
            
            email_password = st.text_input(
                "Contraseña de Aplicación de Gmail", 
                type="password",
                help="No uses tu contraseña normal, usa una contraseña de aplicación"
            )
            
            col1, col2 = st.columns(2)
            with col1:
                smtp_server = st.text_input(
                    "Servidor SMTP",
                    value=config_actual[2] if config_actual else "smtp.gmail.com"
                )
            with col2:
                smtp_port = st.number_input(
                    "Puerto SMTP",
                    value=config_actual[3] if config_actual else 587,
                    min_value=1,
                    max_value=65535
                )
            
            submitted = st.form_submit_button("💾 Guardar Configuración Email", use_container_width=True)
            
            if submitted:
                if email_sender and email_password:
                    guardar_config_email(email_sender, email_password, smtp_server, smtp_port)
                    st.success("✅ Configuración de email guardada")
                    
                    # Probar envío
                    st.info("Enviando email de prueba...")
                    success, mensaje = enviar_email(
                        email_sender,
                        "Test - Sistema de Gestión de Guardias",
                        "<h2>✅ Configuración Correcta</h2><p>El sistema de emails está funcionando correctamente.</p>"
                    )
                    
                    if success:
                        st.success("✅ Email de prueba enviado correctamente")
                    else:
                        st.error(f"❌ {mensaje}")
                else:
                    st.error("Por favor complete todos los campos")
        
        st.markdown("---")
    
    st.subheader("📦 Backup de Datos")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Crear Backup Manual")
        if st.button("💾 Generar Backup Excel", use_container_width=True):
            backup_to_excel()
            st.success("✅ Backup creado exitosamente")
            
            with open(EXCEL_FILE, 'rb') as f:
                st.download_button(
                    label="📥 Descargar Backup",
                    data=f,
                    file_name=f"backup_guardias_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
    
    with col2:
        st.markdown("### Base de Datos")
        if os.path.exists(DB_FILE):
            size = os.path.getsize(DB_FILE) / 1024
            st.info(f"📊 Tamaño BD: {size:.2f} KB")
        
        if os.path.exists(EXCEL_FILE):
            size_excel = os.path.getsize(EXCEL_FILE) / 1024
            st.info(f"📊 Tamaño Excel: {size_excel:.2f} KB")
    
    st.markdown("---")
    st.subheader("ℹ️ Información del Sistema")
    st.info(f"""
    - **Base de datos:** SQLite
    - **Backup automático:** Sí (cada operación)
    - **Notificaciones:** Email (Gmail)
    - **Ubicación datos:** `{DATA_DIR}`
    - **Versión:** 2.0
    """)

# Inicialización y ejecución
def main():
    """Función principal"""
    init_database()
    
    # Inicializar session state
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    
    # Mostrar página según estado de login
    if st.session_state.logged_in:
        main_page()
    else:
        login_page()

if __name__ == "__main__":
    main()
