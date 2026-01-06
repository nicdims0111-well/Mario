import streamlit as st

st.set_page_config(page_title="Grid Mario Game", layout="centered")

st.title("🎮 Grid Mario (Streamlit Edition)")

# =====================
# INISIALISASI GAME
# =====================
LEVEL = [
    ["🧱","🧱","🧱","🧱","🧱","🧱"],
    ["🧱","🙂"," ","🍄"," ","🧱"],
    ["🧱"," ","🧱"," "," ","🧱"],
    ["🧱"," "," "," ","🚩","🧱"],
    ["🧱","🧱","🧱","🧱","🧱","🧱"],
]

ROWS = len(LEVEL)
COLS = len(LEVEL[0])

if "player_pos" not in st.session_state:
    st.session_state.player_pos = [1, 1]
    st.session_state.score = 0
    st.session_state.win = False

# =====================
# FUNGSI RENDER MAP
# =====================
def draw_map():
    grid = [row.copy() for row in LEVEL]
    r, c = st.session_state.player_pos
    grid[r][c] = "🙂"
    for row in grid:
        st.write(" ".join(row))

# =====================
# GERAK PEMAIN
# =====================
def move(dr, dc):
    if st.session_state.win:
        return

    r, c = st.session_state.player_pos
    nr, nc = r + dr, c + dc

    if LEVEL[nr][nc] == "🧱":
        return

    if LEVEL[nr][nc] == "🍄":
        st.session_state.score += 1
        LEVEL[nr][nc] = " "

    if LEVEL[nr][nc] == "🚩":
        st.session_state.win = True

    st.session_state.player_pos = [nr, nc]

# =====================
# TAMPILAN GAME
# =====================
draw_map()

st.write(f"⭐ Skor: {st.session_state.score}")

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

if st.session_state.win:
    st.success("🎉 Kamu menang!")
    if st.button("🔄 Main Lagi"):
        st.session_state.clear()
        st.experimental_rerun()
