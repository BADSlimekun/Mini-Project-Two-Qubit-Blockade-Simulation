import sys, pathlib

sys.path.append(str(pathlib.Path(__file__).resolve().parent / "src"))

import streamlit as st, numpy as np, matplotlib.pyplot as plt
from rydberg.model import simulate_populations, ideal_cz_unitary, average_gate_fidelity

st.set_page_config(page_title="Rydberg Blockade CZ", layout="centered")
st.title("Rydberg Blockade • Two-Qubit Toy Simulator")

col1, col2 = st.columns(2)
with col1:
    Omega = st.slider("Rabi Ω", 0.0, 10.0, 2.0, 0.1)
    Delta = st.slider("Detuning Δ", -20.0, 20.0, 0.0, 0.5)
    V = st.slider("Interaction V", 0.0, 50.0, 20.0, 1.0)
with col2:
    T = st.slider("Total time T", 0.1, 10.0, 3.0, 0.1)
    steps = st.slider("Time steps", 50, 400, 200, 10)
    init_state = st.selectbox("Initial state", ["gg","gr","rg","rr"])

t = np.linspace(0, T, steps)

try:
    res = simulate_populations(init_state, t, Omega, Delta, V)
    st.subheader("Populations vs time")
    fig, ax = plt.subplots()
    for label, y in res.items():
        ax.plot(t, y, label=label)
    ax.set_xlabel("t"); ax.set_ylabel("Population"); ax.set_ylim(0,1.0); ax.legend()
    st.pyplot(fig)
except Exception as e:
    st.warning("Install QuTiP to run the full simulation. " + str(e))

st.subheader("Idealized CZ (interaction only)")
t_cz = st.slider("Gate time t (≈ π/V for CZ)", 0.0, 6.283, 3.141, 0.01)
U = ideal_cz_unitary(V, t_cz)
F = average_gate_fidelity(U)
st.write(f"Average gate fidelity vs CZ: **{F:.6f}**")
