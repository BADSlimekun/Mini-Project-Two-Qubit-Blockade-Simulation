import numpy as np
from rydberg.model import ideal_cz_unitary, cz_target_unitary, average_gate_fidelity

def test_cz_unitary_shape():
    U = ideal_cz_unitary(1.0, np.pi)
    assert U.shape == (4,4)

def test_cz_phase_pi():
    U = ideal_cz_unitary(2.0, np.pi/2)  # V t = π -> -1 on |rr>
    assert np.allclose(U[3,3], -1+0j)

def test_avg_fidelity_ideal():
    U_target = cz_target_unitary()
    F = average_gate_fidelity(U_target)
    assert np.isclose(F, 1.0)
