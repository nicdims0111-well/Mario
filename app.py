import streamlit as st

# =====================
# KONFIGURASI HALAMAN
# =====================
st.set_page_config(
    page_title="Grid Mario - Streamlit",
    page_icon="🎮",
    layout="centered"
)

st.title("🎮 Grid Mario (Streamlit Edition)")

# =====================
# LEVEL MAP (STATIC)
# =====================
LEVEL_TEMPLATE = [
    ["🧱","🧱","🧱","🧱","🧱","🧱"],
    ["🧱"," "," ","🍄"," ","🧱"],
    ["🧱"," ","🧱"," "," ","🧱"],
    ["🧱","🙂"," "," ","🚩","🧱"],
    ["🧱","🧱","🧱","🧱","🧱","🧱"],
]

START_POS = (3, 1)

# =====================
# INIT SESSION STATE
# =====================
def init_state():
    if "map" not in st.session_state:
        st.session_state.map = [row.copy() for row in LEVEL_TEMPLATE]
    if "player_pos" not in st.session_state:
        st.session_state.player_pos = list(START_POS)
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "win" not in st.session_state:
        st.session_state.win = False

init_state()

ROWS = len(st.session_state.map)
COLS = len(st.session_state.map[0])

# =====================
# RENDER MAP
# =====================
def draw_map():
    grid = [row.copy() for row in st.session_state.map]
    r, c = st.session_state.player_pos
    grid[r][c] = "🙂"

    for row in grid:
        st.write(" ".join(row))

# =====================
# GERAK PEMAIN
# =====================
def move(dr, dc):
    if st.session_state.get("win", False):
        return

    r, c = st.session_state.player_pos
    nr, nc = r + dr, c + dc

    # Boundary check
    if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS:
        return

    cell = st.session_state.map[nr][nc]

    if cell == "🧱":
        return

    if cell == "🍄":
        st.session_state.score += 1
        st.session_state.map[nr][nc] = " "

    if cell == "🚩":
        st.session_state.win = True

    st.session_state.player_pos = [nr, nc]

# =====================
# TAMPILAN GAME
# =====================
draw_map()

st.markdown(f"### ⭐ Skor: {st.session_state.score}")

col1, col2, col3 = st.columns(3)
with col2:
    st.button("⬆️", on_click=move, args=(-1, 0))

col4, col5, col6 = st.columns(3)
with col4:
    st.button("⬅️", on_click=move, args=(0, -1))
with col5:
    st.button("⬇️", on_click=move, args=(1, 0))
with col6:
    st.button("➡️", on_click=move, args=(0, 1))

# =====================
# STATUS MENANG
# =====================
if st.session_state.win:
    st.success("🎉 Selamat! Kamu mencapai bendera!")
    if st.button("🔄 Main Lagi"):
        st.session_state.map = [row.copy() for row in LEVEL_TEMPLATE]
        st.session_state.player_pos = list(START_POS)
        st.session_state.score = 0
        st.session_state.win = False
        st.experimental_rerun()
