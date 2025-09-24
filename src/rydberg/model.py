import numpy as np

try:
    from qutip import basis, tensor, qeye, mesolve, sigmax
    QUTIP_AVAILABLE = True
except Exception:
    QUTIP_AVAILABLE = False

# Single-qubit basis (|g>=|0>, |r>=|1>)
if QUTIP_AVAILABLE:
    g = basis(2, 0)
    r = basis(2, 1)
else:
    g = r = None  # placeholders

def projector_rr():
    """Return |rr><rr| as (QuTiP Qobj if available; else 4x4 numpy array)."""
    if QUTIP_AVAILABLE:
        rr = tensor(r, r)
        return rr * rr.dag()
    P = np.zeros((4,4), dtype=complex)
    P[3,3] = 1.0
    return P

def rydberg_hamiltonian(Omega: float, Delta: float, V: float):
    """Two-qubit toy Hamiltonian: H = (Omega/2) sum_i sigma_x^(i) + Delta sum_i |r><r|_i + V |rr><rr|."""
    if not QUTIP_AVAILABLE:
        raise RuntimeError("QuTiP required for Hamiltonian construction.")
    sx = sigmax()
    Pr = r * r.dag()
    H_drive = 0.5 * Omega * (tensor(sx, qeye(2)) + tensor(qeye(2), sx))
    H_det   = Delta * (tensor(Pr, qeye(2)) + tensor(qeye(2), Pr))
    H_int   = V * projector_rr()
    return H_drive + H_det + H_int

def _init_state(label: str):
    if not QUTIP_AVAILABLE:
        raise RuntimeError("QuTiP required for state construction.")
    mapping = {
        "gg": tensor(g, g),
        "gr": tensor(g, r),
        "rg": tensor(r, g),
        "rr": tensor(r, r),
    }
    return mapping[label]

def simulate_populations(init_label: str, tlist, Omega: float, Delta: float, V: float):
    """Return dict of populations {P_gg, P_gr, P_rg, P_rr} over time list."""
    if not QUTIP_AVAILABLE:
        raise RuntimeError("QuTiP required for simulation.")
    psi0 = _init_state(init_label)
    H = rydberg_hamiltonian(Omega, Delta, V)
    res = mesolve(H, psi0, tlist, [], [])
    proj = {
        "gg": tensor(basis(2,0), basis(2,0)),
        "gr": tensor(basis(2,0), basis(2,1)),
        "rg": tensor(basis(2,1), basis(2,0)),
        "rr": tensor(basis(2,1), basis(2,1)),
    }
    out = {}
    for key in ["gg","gr","rg","rr"]:
        P = []
        P_op = proj[key] * proj[key].dag()
        for ket in res.states:
            rho = ket * ket.dag()
            P.append((P_op.dag() * rho * P_op).tr().real)
        out["P_"+key] = np.array(P)
    return out

# ----- Idealized interaction-only CZ (does not require QuTiP) -----

def ideal_cz_unitary(V: float, t: float):
    """U = exp(-i V t |rr><rr|) = diag(1,1,1,exp(-i V t))."""
    phase = np.exp(-1j * V * t)
    U = np.eye(4, dtype=complex)
    U[3,3] = phase
    return U

def cz_target_unitary():
    """Ideal CZ = diag(1,1,1,-1)."""
    U = np.eye(4, dtype=complex)
    U[3,3] = -1
    return U

def average_gate_fidelity(U: np.ndarray, U_target: np.ndarray = None):
    """Average gate fidelity between U and U_target for 2-qubit gates: F = (|Tr(V†U)|^2 + d) / (d^2 + d), d=4."""
    if U_target is None:
        U_target = cz_target_unitary()
    d = 4
    tr = np.trace(U_target.conj().T @ U)
    return (np.abs(tr)**2 + d) / (d**2 + d)
