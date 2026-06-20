import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from itertools import groupby

# --- Diccionari d'Idiomes ---
textos = {
    "Català": {
        "titol": "☀️ Assistent de Ganxet PRO",
        "q_quadrats": "### 📏 1. Quants quadrats té el patró original?",
        "col": "Columnes (Horitzontal)",
        "fil": "Files (Vertical)",
        "mostra": "### 📐 2. La teva Mostra (Només visual)",
        "mostra_info": "No altera el patró, només adapta la graella visual a la forma dels teus punts.",
        "amplada": "CM Amplada",
        "punts_h": "Punts horitz.",
        "alcada": "CM Alçada",
        "files_v": "Files vert.",
        "puja": "### ✂️ 3. Carrega la imatge (Sense números)",
        "puja_btn": "Puja el teu arxiu PNG/JPG",
        "ant": "◀ Fila Anterior",
        "seg": "Fila Següent ▶",
        "fila": "Fila",
        "graella": "### Graella Digitalitzada",
        "dir_d_e": "Dreta a Esquerra ⬅️",
        "dir_e_d": "Esquerra a Dreta ➡️",
        "plens": "Plens ⬛",
        "buits": "Buits ⬜",
        "direccio": "Direcció",
        "teixeix": "Teixeix",
        "espera": "👆 Puja la teva imatge retallada per començar."
    },
    "Castellano": {
        "titol": "☀️ Asistente de Ganchillo PRO",
        "q_quadrats": "### 📏 1. ¿Cuántos cuadrados tiene el patrón original?",
        "col": "Columnas (Horizontal)",
        "fil": "Filas (Vertical)",
        "mostra": "### 📐 2. Tu Muestra (Solo visual)",
        "mostra_info": "No altera el patrón, solo adapta la cuadrícula visual a la forma de tus puntos.",
        "amplada": "CM Ancho",
        "punts_h": "Puntos horiz.",
        "alcada": "CM Alto",
        "files_v": "Filas vert.",
        "puja": "### ✂️ 3. Carga la imagen (Sin números)",
        "puja_btn": "Sube tu archivo PNG/JPG",
        "ant": "◀ Fila Anterior",
        "seg": "Fila Siguiente ▶",
        "fila": "Fila",
        "graella": "### Cuadrícula Digitalizada",
        "dir_d_e": "Derecha a Izquierda ⬅️",
        "dir_e_d": "Izquierda a Derecha ➡️",
        "plens": "Llenos ⬛",
        "buits": "Vacíos ⬜",
        "direccio": "Dirección",
        "teixeix": "Teje",
        "espera": "👆 Sube tu imagen recortada para empezar."
    },
    "English": {
        "titol": "☀️ Crochet Assistant PRO",
        "q_quadrats": "### 📏 1. How many squares in the pattern?",
        "col": "Columns (Horizontal)",
        "fil": "Rows (Vertical)",
        "mostra": "### 📐 2. Your Gauge (Visual only)",
        "mostra_info": "Does not alter the pattern, only adapts the visual grid to the shape of your stitches.",
        "amplada": "CM Width",
        "punts_h": "Horiz. stitches",
        "alcada": "CM Height",
        "files_v": "Vert. rows",
        "puja": "### ✂️ 3. Upload image (No numbers)",
        "puja_btn": "Upload PNG/JPG file",
        "ant": "◀ Previous Row",
        "seg": "Next Row ▶",
        "fila": "Row",
        "graella": "### Digitized Grid",
        "dir_d_e": "Right to Left ⬅️",
        "dir_e_d": "Left to Right ➡️",
        "plens": "Filled ⬛",
        "buits": "Empty ⬜",
        "direccio": "Direction",
        "teixeix": "Stitch",
        "espera": "👆 Upload your cropped image to start."
    }
}

# --- Configuració inicial ---
st.set_page_config(page_title="Assistent Filet Crochet PRO", page_icon="🧶", layout="centered")

# --- Selector d'Idioma ---
lang = st.selectbox("🌐 Idioma / Language:", ["Català", "Castellano", "English"])
t = textos[lang] # Carreguem el diccionari de l'idioma seleccionat

st.title(t["titol"])

# --- 1. Mides del Patró ---
st.write(t["q_quadrats"])
col_w, col_h = st.columns(2)
amplada = col_w.number_input(t["col"], min_value=1, value=41)
alcada = col_h.number_input(t["fil"], min_value=1, value=27)

# --- 2. La Teva Mostra (Gauge) ---
st.write(t["mostra"])
st.info(t["mostra_info"])
col1, col2, col3, col4 = st.columns(4)
cm_w = col1.number_input(t["amplada"], value=4.5, step=0.5)
punts_m = col2.number_input(t["punts_h"], value=9, step=1)
cm_h = col3.number_input(t["alcada"], value=4.5, step=0.5)
files_m = col4.number_input(t["files_v"], value=4, step=1)

# --- 3. Carregar Imatge ---
st.write(t["puja"])
arxiu_pujat = st.file_uploader(t["puja_btn"], type=["png", "jpg", "jpeg"])

if arxiu_pujat is not None:
    # --- LECTURA DEL PATRÓ ---
    img = Image.open(arxiu_pujat).convert("RGB")
    img_array = np.array(img)
    alçada_img, amplada_img, _ = img_array.shape
    
    mida_quadrat_w = amplada_img / amplada
    mida_quadrat_h = alçada_img / alcada
    
    patro_processat = []
    valors_lluminositat = []
    
    for fila in range(alcada):
        fila_actual = []
        for col in range(amplada):
            y = int((fila + 0.5) * mida_quadrat_h)
            x = int((col + 0.5) * mida_quadrat_w)
            r, g, b = img_array[y, x]
            lluminositat = (int(r) + int(g) + int(b)) / 3
            fila_actual.append(lluminositat)
            valors_lluminositat.append(lluminositat)
        patro_processat.append(fila_actual)
        
    llindar = sum(valors_lluminositat) / len(valors_lluminositat)
    fons_es_fosc = patro_processat[0][0] < llindar 

    patro_final = []
    for fila_valors in patro_processat:
        fila_binaria = []
        for valor in fila_valors:
            if fons_es_fosc:
                fila_binaria.append(0 if valor < llindar else 1)
            else:
                fila_binaria.append(0 if valor > llindar else 1)
        patro_final.append(fila_binaria)

    st.session_state.patro = patro_final
    
    if 'nom_arxiu' not in st.session_state or st.session_state.nom_arxiu != arxiu_pujat.name:
        st.session_state.fila_actual = 1
        st.session_state.nom_arxiu = arxiu_pujat.name

    total_files = alcada

    # --- Funció d'Instruccions ---
    def comptar_punts(fila_llista, direccio_nativa):
        fila_processar = fila_llista if direccio_nativa == t["dir_e_d"] else fila_llista[::-1]
        instruccions = []
        for valor, grup in groupby(fila_processar):
            quantitat = len(list(grup))
            tipus = t["plens"] if valor == 1 else t["buits"]
            instruccions.append(f"{quantitat} {tipus}")
        return " ➖ ".join(instruccions)

    # --- Controls de Navegació ---
    st.write("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button(t["ant"]) and st.session_state.fila_actual > 1:
            st.session_state.fila_actual -= 1
    with col2:
        st.write(f"### {t['fila']}: {st.session_state.fila_actual} / {total_files}")
    with col3:
        if st.button(t["seg"]) and st.session_state.fila_actual < total_files:
            st.session_state.fila_actual += 1

    index_fila = st.session_state.fila_actual - 1 
    fila_dades = st.session_state.patro[total_files - 1 - index_fila] 
    
    direccio_logica = t["dir_d_e"] if st.session_state.fila_actual % 2 != 0 else t["dir_e_d"]

    # --- TEXTOS GEGANTS (La Màgia) ---
    st.info(f"## 🧭 {t['direccio']}: **{direccio_logica}**")
    st.success(f"# 🧶 {t['teixeix']}:\n# {comptar_punts(fila_dades, direccio_logica)}")

    # --- Graella Visual ---
    st.write(t["graella"])
    
    stitch_w = cm_w / punts_m
    stitch_h = cm_h / files_m
    aspect_grafic = stitch_h / stitch_w

    fig, ax = plt.subplots(figsize=(10, 8))
    matriu_rgb = np.zeros((total_files, amplada, 3))

    for i in range(total_files):
        for j in range(amplada):
            y_grafic = total_files - 1 - i
            valor = st.session_state.patro[i][j]
            
            if y_grafic < index_fila:
                matriu_rgb[y_grafic][j] = [0.85, 0.85, 0.85] if valor == 0 else [0.6, 0.6, 0.6]
            elif y_grafic == index_fila:
                matriu_rgb[y_grafic][j] = [1.0, 1.0, 1.0] if valor == 0 else [0.0, 0.0, 0.0]
            else:
                matriu_rgb[y_grafic][j] = [0.95, 0.95, 0.95] if valor == 0 else [0.15, 0.15, 0.15]

    ax.imshow(matriu_rgb, origin='lower', aspect=aspect_grafic)

    ax.set_xticks(np.arange(-0.5, amplada, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, total_files, 1), minor=True)
    ax.grid(which='minor', color='#888888', linestyle='-', linewidth=0.5)
    
    ax.axhline(y=index_fila, color='red', linewidth=3)
    ax.tick_params(which='both', bottom=False, left=False, labelbottom=False, labelleft=False)

    st.pyplot(fig)

else:
    st.info(t["espera"])
