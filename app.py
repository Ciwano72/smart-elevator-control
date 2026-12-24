
import streamlit as st
import time
from controller import is_overloaded, is_blocked, next_floor

st.set_page_config(
    page_title="Smart Elevator Control",
    page_icon="logo.png"
)
st.logo("logo.png", size="large")
st.markdown("""
<style>
[data-testid="stLogo"] {
    height: 48px !important;
    width: auto !important;
}
</style>
""", unsafe_allow_html=True)
st.title("🛗 Intelligente Aufzugsteuerung")
st.caption("Mechatronik & Industrielle Automatisierung")
st.info("Lernsimulation – keine reale Aufzugsteuerung.")

if "current_floor" not in st.session_state:
    st.session_state.current_floor = 0

if "door_open" not in st.session_state:
    st.session_state.door_open = True

target_floor = st.selectbox(
    "Zielstockwerk auswählen", [0, 1, 2, 3, 4]
)

weight = st.slider("Belastung (kg)", 0, 800, 0)

max_weight = 500

overload = is_overloaded(weight)

if overload:
    st.error("Überlast! Fahrt nicht möglich.")
else:
    st.success("Belastung zulässig.")

motor_fault = st.checkbox("Motorstörung simulieren")

if motor_fault:
    st.error("E01 - Motorstörung erkannt!")

blocked = is_blocked(weight, motor_fault)

start = st.button("Aufzug starten", disabled=blocked)
left, middle, right = st.columns(3)

floor_display = left.empty()
status_display = middle.empty()
door_display = right.empty()

st.subheader("Aufzugschacht")

shaft = st.empty()

def draw_elevator(current_floor):
    html = ""

    for floor in range(4, -1, -1):
        active = floor == current_floor
        color = "#167D68" if active else "#303640"

        if active:
            cabin = "🛗 AUFZUG"
        else:
            cabin = "▯"

        html += f"""
        <div style="background:{color};
        border:1px solid #687080;
        border-radius:8px;
        padding:20px;
        margin:5px;
        color:white;
        display:flex;
        justify-content:space-between;">
        <b>Stockwerk {floor}</b>
        <b>{cabin}</b>
        </div>
        """

    shaft.markdown(html, unsafe_allow_html=True)
    floor_display.metric("Aktuelles Stockwerk", current_floor)

def update_door():
    if st.session_state.door_open:
        door_display.metric("Türstatus", "Geöffnet")
    else:
        door_display.metric("Türstatus", "Geschlossen")

st.session_state.door_open = True

draw_elevator(st.session_state.current_floor)
update_door()

if blocked:
    status_display.metric("Betriebsstatus", "Gesperrt")
else:
    status_display.metric("Betriebsstatus", "Bereit")

if start:
    if st.session_state.current_floor != target_floor:
        status_display.metric("Betriebsstatus", "Tür schließt")
        time.sleep(1)

        st.session_state.door_open = False
        update_door()

        while st.session_state.current_floor != target_floor:
            if st.session_state.current_floor < target_floor:
                status_display.metric("Betriebsstatus", "↑ Aufwärts")
                time.sleep(1)
                st.session_state.current_floor = next_floor(st.session_state.current_floor, target_floor)
            else:
                status_display.metric("Betriebsstatus", "↓ Abwärts")
                time.sleep(1)
                st.session_state.current_floor = next_floor(st.session_state.current_floor, target_floor)

            draw_elevator(st.session_state.current_floor)

        status_display.metric("Betriebsstatus", "Tür öffnet")
        time.sleep(1)

        st.session_state.door_open = True
        update_door()

    status_display.metric("Betriebsstatus", "Angekommen")
    st.success("Zielstockwerk erreicht!")

st.divider()
st.caption("© 2026 Jwan Rasul | JR")
st.caption("Entwickelt von Jwan Rasul")