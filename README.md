# Rydberg Blockade CZ

## Quickstart

```bash
python -m venv .venv
Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Run CLI sweep (saves figures to data/)
python -m rydberg.sweep --Omega 2.0 --V 20.0 --T 3.0 --detuning-min -20 --detuning-max 20 --steps 81

# Interactive app
streamlit run app.py

# Tests
pytest -q
```
Outputs go to `data/`.

---

## Physics sketch
Basis: `|gg>, |gr>, |rg>, |rr>`. Hamiltonian (toy model):
```
H = (Omega/2) sum_i sigma_x^(i) + Delta sum_i |r><r|_i + V |rr><rr|
```
Large `V` lifts `|rr>` -> **blockade** (suppresses double excitation). For a minimal **CZ**, evolve under `H_int = V |rr><rr|` with drive off for `t = pi/V`: only `|rr>` picks up a -1 phase.

