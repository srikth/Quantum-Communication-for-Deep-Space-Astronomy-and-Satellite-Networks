
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LAM = 850e-9      # wavelength, m
REP = 1e8         # pulse / pair rate, Hz
MU = 0.5          # mean photons per signal pulse
Y0 = 1e-6         # background + dark count probability per pulse
E_DET = 0.015     # optical error rate

def transmission(L, Dt, Dr, eta_other=0.1):
    """End-to-end efficiency; eta_other = atmosphere x optics x detector."""
    w0 = Dt / 2 * 0.89
    w = w0 * np.sqrt(1 + (LAM * L / (np.pi * w0**2))**2)    # beam radius at range
    return eta_other * -np.expm1(-2 * (Dr / 2)**2 / w**2)

def h2(x):
    x = np.clip(x, 1e-12, 1 - 1e-12)
    return -x*np.log2(x) - (1-x)*np.log2(1-x)

def key_rate(eta):
    """Decoy-state BB84 secret key rate, bit/s."""
    sig = -np.expm1(-eta * MU)
    Q = Y0 + sig
    E = (0.5*Y0 + E_DET*sig) / Q
    Y1 = Y0 + eta
    Q1 = Y1 * MU * np.exp(-MU)
    e1 = (0.5*Y0 + E_DET*eta) / Y1
    R = 0.5 * (-1.16*Q*h2(E) + Q1*(1 - h2(e1)))
    return np.maximum(R, 0) * REP

def slant_range(elev_deg, alt=500e3, Re=6371e3):
    s = np.sin(np.radians(elev_deg))
    return np.sqrt((Re*s)**2 + alt**2 + 2*Re*alt) - Re*s

if __name__ == "__main__":
    Dt, Dr = 0.3, 1.0                              # satellite and ground apertures, m
    print("LEO 500 km downlink:")
    for el in (20, 45, 90):
        eta = transmission(slant_range(el), Dt, Dr)
        print(f"  elevation {el:2d} deg: loss {-10*np.log10(eta):.1f} dB, "
              f"key {key_rate(eta)/1e3:.0f} kbit/s, "
              f"entangled pairs (two equal links) {REP*eta**2:.0f}/s")
    targets = {"Moon": 3.84e8, "Mars (average)": 2.25e11, "Jupiter": 7.8e11}
    print("Deep space, 1 m transmitter, 10 m receiver:")
    for name, L in targets.items():
        eta = transmission(L, 1.0, 10.0)
        print(f"  {name}: loss {-10*np.log10(eta):.0f} dB, {REP*MU*eta:.2e} photons/s, "
              f"key {key_rate(eta):.2e} bit/s")

    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.5))
    el = np.linspace(10, 90, 100)
    for dr in (0.6, 1.0, 1.8):
        a.plot(el, key_rate(transmission(slant_range(el), Dt, dr))/1e3, label=f"Receiver {dr} m")
    a.set(xlabel="Elevation (deg)", ylabel="Key rate (kbit/s)", title="LEO satellite QKD")
    L = np.logspace(5.5, 12, 300)
    for dt, dr in ((0.3, 1), (1, 10)):
        b.loglog(L/1e3, REP*MU*transmission(L, dt, dr), label=f"{dt} m to {dr} m")
    for name, d in targets.items():
        b.axvline(d/1e3, ls=":", c="gray"); b.text(d/1e3, 1e5, name, rotation=90)
    b.set(xlabel="Distance (km)", ylabel="Detected photons/s", title="Photon budget")
    for ax in (a, b):
        ax.legend(); ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("quantum_link_results.png", dpi=140)
