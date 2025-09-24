import argparse, numpy as np, matplotlib.pyplot as plt
from pathlib import Path
from .model import simulate_populations, ideal_cz_unitary, average_gate_fidelity

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--Omega", type=float, default=2.0)
    p.add_argument("--V", type=float, default=20.0)
    p.add_argument("--T", type=float, default=3.0)
    p.add_argument("--detuning-min", type=float, default=-20.0)
    p.add_argument("--detuning-max", type=float, default=20.0)
    p.add_argument("--steps", type=int, default=81)
    p.add_argument("--init", type=str, default="gg", choices=["gg","gr","rg","rr"])
    args = p.parse_args()

    dets = np.linspace(args["detuning_min"] if hasattr(args, "__getitem__") else args.detuning_min,
                       args["detuning_max"] if hasattr(args, "__getitem__") else args.detuning_max,
                       args["steps"] if hasattr(args, "__getitem__") else args.steps)
    P_rr_final = []
    t = np.linspace(0, args["T"] if hasattr(args, "__getitem__") else args.T, 200)
    try:
        for D in dets:
            res = simulate_populations(args["init"] if hasattr(args, "__getitem__") else args.init, t,
                                       args["Omega"] if hasattr(args, "__getitem__") else args.Omega, D,
                                       args["V"] if hasattr(args, "__getitem__") else args.V)
            P_rr_final.append(res["P_rr"][-1])
    except Exception as e:
        print("QuTiP simulation failed or not installed; install requirements.txt.", e)
        return

    data_dir = Path(__file__).resolve().parents[2] / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    plt.figure()
    plt.plot(dets, P_rr_final)
    plt.xlabel("Detuning Δ")
    plt.ylabel("Final P_rr")
    plt.title("|rr> population vs detuning")
    fig1 = data_dir / "prr_vs_detuning.png"
    plt.savefig(fig1, dpi=160, bbox_inches="tight")
    print("Saved:", fig1)

    tt = np.linspace(0, 2*np.pi/(args["V"] if hasattr(args, "__getitem__") else args.V) if (args["V"] if hasattr(args, "__getitem__") else args.V) > 0 else 1.0, 200)
    F = [average_gate_fidelity(ideal_cz_unitary(args["V"] if hasattr(args, "__getitem__") else args.V, ti)) for ti in tt]
    plt.figure()
    plt.plot(tt, F)
    plt.xlabel("Gate time t")
    plt.ylabel("Avg gate fidelity vs CZ")
    plt.title("Ideal CZ fidelity under H_int = V|rr><rr|")
    fig2 = data_dir / "fidelity_vs_time.png"
    plt.savefig(fig2, dpi=160, bbox_inches="tight")
    print("Saved:", fig2)

if __name__ == "__main__":
    main()
