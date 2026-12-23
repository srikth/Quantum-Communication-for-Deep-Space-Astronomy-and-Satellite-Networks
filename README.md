# Quantum Communication for Deep-Space Astronomy and Satellite Networks

<p align="center">
<strong>Quantum Technologies | Satellite Quantum Communication | Deep-Space Optical Links | Quantum Key Distribution | Applied Photonics</strong>
</p>

<p align="center">
<img src="quantum_link_results.png" alt="LEO satellite quantum key distribution performance and deep-space photon budget" width="100%">
</p>

## Overview

Reliable communication across Earth–space and interplanetary distances presents significant challenges due to optical diffraction, signal attenuation, limited photon collection efficiency, and the technological constraints of space-based communication systems.

Quantum communication offers an alternative framework for distributing secure cryptographic keys and quantum information across free-space optical links.

This project develops a computational framework for investigating satellite-based Quantum Key Distribution (QKD) and deep-space optical communication performance.

The implementation combines Gaussian beam propagation, aperture-dependent optical transmission, a simplified decoy-state BB84 secret-key rate model, and photon-budget calculations.

Two communication scenarios are investigated:

1. **LEO satellite-to-ground quantum communication:** Investigates the effect of satellite elevation and receiver telescope aperture on quantum key generation rates.
2. **Deep-space optical communication:** Estimates photon collection rates over interplanetary distances, considering the Moon, Mars, and Jupiter as reference destinations.

The framework explores how optical aperture dimensions and propagation distance influence photon collection efficiency and the potential performance of quantum communication links.

## Research Objectives

- Model free-space optical transmission for satellite-based quantum communication.
- Investigate quantum key distribution using a decoy-state BB84 framework.
- Calculate Gaussian beam diffraction over long communication distances.
- Evaluate aperture-dependent photon collection efficiency.
- Investigate LEO satellite-to-ground communication performance.
- Examine the influence of satellite elevation on quantum key generation rates.
- Compare receiver telescope apertures of different dimensions.
- Estimate photon budgets across lunar and planetary distances.
- Explore the optical link requirements of future deep-space quantum networks.
- Develop a computational framework connecting quantum information, photonics, and space communication.

## 1. Physical and Computational Framework

The communication model investigates the propagation of optical photons between a transmitting telescope and a receiving aperture.

The implementation uses an optical wavelength of:

\[
\lambda=850\ \mathrm{nm}
\]

The optical transmission efficiency depends on beam divergence, propagation distance, and receiving aperture dimensions.

### Simulation Parameters

| Parameter | Value |
|---|---:|
| Optical wavelength | 850 nm |
| Photon/pulse repetition rate | \(10^8\) Hz |
| Mean photons per signal pulse | 0.5 |
| Background and dark-count probability | \(10^{-6}\) |
| Optical detection error rate | 1.5% |
| Additional optical efficiency | 0.1 |
| LEO orbital altitude | 500 km |
| Earth radius | 6,371 km |

These are model input assumptions rather than measured hardware specifications.

## 2. Gaussian Beam Propagation

The optical communication link is modelled using Gaussian beam propagation.

The initial beam waist is approximated as:

\[
w_0=0.89\frac{D_t}{2}
\]

where:

- \(D_t\): Transmitter aperture diameter.
- \(w_0\): Initial Gaussian beam radius.

As the beam propagates through free space, its radius increases according to:

\[
w(L)=w_0
\sqrt{
1+
\left(
\frac{\lambda L}{\pi w_0^2}
\right)^2
}
\]

where:

- \(L\): Communication distance.
- \(\lambda\): Optical wavelength.
- \(w(L)\): Beam radius at the receiver.

This relationship describes diffraction-driven beam expansion.

At increasing distances, the expanding beam reduces the fraction of transmitted photons that can be collected by a finite receiving aperture.

## 3. Aperture-Dependent Optical Transmission

The end-to-end transmission efficiency is approximated by:

\[
\eta(L)=
\eta_{\mathrm{other}}
\left[
1-\exp\left(
-\frac{2(D_r/2)^2}{w(L)^2}
\right)
\right]
\]

where:

- \(D_r\): Receiver aperture diameter.
- \(w(L)\): Beam radius at the receiver.
- \(\eta_{\mathrm{other}}\): Additional optical, atmospheric, and detector efficiency factor.

The simulation uses:

\[
\eta_{\mathrm{other}}=0.1
\]

The model assumes a centred circular receiving aperture and an idealized Gaussian intensity distribution.

The transmission calculation allows the framework to investigate how telescope dimensions influence photon collection efficiency.

## 4. LEO Satellite-to-Ground Quantum Communication

The first simulation investigates a satellite operating in Low Earth Orbit.

The assumed orbital altitude is:

\[
h=500\ \mathrm{km}
\]

The slant range between the satellite and ground station depends on the elevation angle.

The implementation calculates the communication distance using:

\[
L(\theta)=
\sqrt{
(R_E\sin\theta)^2+
h^2+
2R_Eh
}
-
R_E\sin\theta
\]

where:

- \(R_E\): Earth radius.
- \(h\): Satellite altitude.
- \(\theta\): Ground-station elevation angle.

The simulation investigates elevation angles between:

\[
10^\circ\leq\theta\leq90^\circ
\]

The transmitter aperture is fixed at:

\[
D_t=0.3\ \mathrm{m}
\]

Three receiver configurations are investigated:

| Configuration | Transmitter | Receiver |
|---|---:|---:|
| 1 | 0.3 m | 0.6 m |
| 2 | 0.3 m | 1.0 m |
| 3 | 0.3 m | 1.8 m |

The optical transmission efficiency is calculated for each configuration.

The resulting efficiency is subsequently used to estimate the corresponding quantum key generation rate.

## 5. Decoy-State BB84 Quantum Key Distribution

The implementation incorporates a simplified decoy-state BB84 secret-key rate model.

BB84 is a quantum cryptographic protocol based on quantum-state preparation and measurement in different bases.

The decoy-state approach helps address security limitations associated with practical weak coherent optical pulses.

The model incorporates signal detection probability, background counts, optical errors, and single-photon contributions.

### 5.1 Signal Detection Probability

The signal detection probability is:

\[
P_{\mathrm{sig}}
=
1-\exp(-\eta\mu)
\]

where:

- \(\eta\): Optical transmission efficiency.
- \(\mu\): Mean photon number per signal pulse.

### 5.2 Overall Gain

The overall detection probability is approximated as:

\[
Q=Y_0+P_{\mathrm{sig}}
\]

where \(Y_0\) represents background and detector dark-count probability.

### 5.3 Quantum Bit Error Rate

The overall error probability is:

\[
E=
\frac{
0.5Y_0+E_{\mathrm{det}}P_{\mathrm{sig}}
}{
Q
}
\]

where \(E_{\mathrm{det}}\) is the assumed optical detection error rate.

### 5.4 Single-Photon Contributions

The implementation uses the following approximate single-photon yield:

\[
Y_1=Y_0+\eta
\]

The corresponding single-photon gain is:

\[
Q_1=Y_1\mu e^{-\mu}
\]

The single-photon error probability is:

\[
e_1=
\frac{
0.5Y_0+E_{\mathrm{det}}\eta
}{
Y_1
}
\]

### 5.5 Binary Entropy Function

The binary entropy function is:

\[
H_2(x)=
-x\log_2(x)
-(1-x)\log_2(1-x)
\]

This function quantifies the information associated with binary error probabilities.

### 5.6 Secret Key Rate

The implemented approximate secret key rate is:

\[
R=
\frac{f_{\mathrm{rep}}}{2}
\left[
-1.16QH_2(E)
+
Q_1\left(1-H_2(e_1)\right)
\right]
\]

where:

- \(f_{\mathrm{rep}}\): Pulse repetition frequency.
- \(Q\): Overall detection gain.
- \(E\): Overall error rate.
- \(Q_1\): Single-photon gain.
- \(e_1\): Single-photon error rate.

Negative calculated rates are clipped to zero.

The result is expressed in bits per second.

**Model qualification:** This is a simplified decoy-state-inspired key-rate calculation using assumed single-photon yield and error expressions. It is not a complete security proof or a full decoy-state parameter-estimation implementation. Finite-key effects, protocol-specific security bounds, and experimental detector behaviour are not modelled.

## 6. Receiver Aperture and Elevation Analysis

The LEO simulation compares the secret key rates obtained using three receiving telescope apertures.

The analysis investigates the relationship between:

- Satellite elevation angle.
- Slant-range distance.
- Optical transmission efficiency.
- Receiving aperture diameter.
- Secret key generation rate.

Larger receiver apertures collect a greater fraction of the transmitted Gaussian beam under the assumed centred-beam model.

The resulting key-rate curves allow comparisons between different optical receiver configurations.

## 7. Deep-Space Optical Communication

The second simulation extends the optical transmission model to interplanetary distances.

The objective is to investigate how diffraction and aperture dimensions influence photon collection over extremely long communication paths.

Three astronomical destinations are included as representative distance scales.

| Destination | Assumed distance |
|---|---:|
| Moon | \(3.84\times10^8\) m |
| Mars (average) | \(2.25\times10^{11}\) m |
| Jupiter | \(7.8\times10^{11}\) m |

Two telescope configurations are investigated:

| Configuration | Transmitter | Receiver |
|---|---:|---:|
| 1 | 1 m | 10 m |
| 2 | 0.3 m | 1 m |

The framework calculates the optical transmission efficiency for each distance and aperture combination.

### 7.1 Detected Photon Rate

The detected photon rate is estimated as:

\[
N_{\mathrm{det}}
=
f_{\mathrm{rep}}\mu\eta
\]

where:

- \(f_{\mathrm{rep}}\): Pulse repetition frequency.
- \(\mu\): Mean photons per pulse.
- \(\eta\): Total modelled optical efficiency.

The result is expressed in detected photons per second.

The photon-budget calculation provides an estimate of how the received photon rate decreases with increasing propagation distance.

### 7.2 Deep-Space Key Rate Estimation

The implementation also evaluates the same approximate BB84 key-rate expression for the deep-space transmission efficiencies.

At sufficiently low photon collection rates, the predicted key rate can become zero after the non-negative clipping operation.

Such predictions should be interpreted within the simplified model assumptions, rather than as evidence of a physically demonstrated interplanetary QKD link.

## 8. Computational Results and Scientific Visualization

### 8.1 LEO Satellite Quantum Key Distribution

![LEO satellite QKD key rate versus elevation angle](quantum_link_results.png)

The first panel displays the estimated secret key rate against satellite elevation angle.

Three receiver apertures are compared:

- 0.6 m receiver.
- 1.0 m receiver.
- 1.8 m receiver.

The model predicts increasing key rates with increasing elevation angle, as the satellite-to-ground slant range decreases.

The larger receiver configurations produce higher predicted key rates because they collect a greater fraction of the transmitted optical beam.

### 8.2 Deep-Space Photon Budget

The second panel displays detected photon rate as a function of communication distance on logarithmic axes.

The two optical configurations are:

- 0.3 m transmitter to 1 m receiver.
- 1 m transmitter to 10 m receiver.

Vertical reference markers indicate the assumed Moon, Mars, and Jupiter distances.

The results illustrate the importance of transmitter and receiver aperture dimensions in long-distance optical communication.

The larger telescope configuration provides improved photon collection efficiency under the model assumptions.

### Scientific Interpretation

The two panels investigate complementary aspects of space-based quantum communication.

The LEO analysis focuses on satellite geometry, elevation, and receiving aperture dimensions.

The deep-space analysis focuses on diffraction-driven optical losses and the photon budget at interplanetary distances.

Together, they demonstrate how optical link geometry and telescope design influence the potential feasibility of future quantum communication systems.

## 9. Computational Workflow

1. Define optical wavelength, photon repetition frequency, and detector parameters.
2. Specify transmitter and receiver aperture dimensions.
3. Calculate Gaussian beam waist and diffraction-driven beam expansion.
4. Estimate aperture-dependent optical transmission efficiency.
5. Calculate LEO satellite-to-ground slant range.
6. Evaluate optical efficiency across different satellite elevation angles.
7. Calculate approximate decoy-state BB84 secret key rates.
8. Compare receiver aperture configurations.
9. Define lunar and planetary reference distances.
10. Estimate interplanetary photon collection rates.
11. Compare deep-space transmitter and receiver configurations.
12. Generate scientific plots of key rate and photon budget.

## 10. Technology Stack

| Technology | Application |
|---|---|
| Python | Computational modelling |
| NumPy | Numerical calculations |
| Matplotlib | Scientific visualization |

## 11. Installation and Execution

### Requirements

```bash
pip install numpy matplotlib
```

### Run the simulation

```bash
python main.py
```

The program calculates LEO satellite communication performance and deep-space photon budgets.

### Generated output

```text
quantum_link_results.png
```

The program also prints the estimated optical losses, key rates, and photon collection rates for the selected reference configurations.

## 12. Project Structure

```text
Quantum-Communication-for-Deep-Space-Astronomy-and-Satellite-Networks/
│
├── main.py
├── quantum_link_results.png
└── README.md
```

## 13. Model Assumptions and Limitations

The following assumptions define the scope of the current computational implementation:

- Optical propagation is modelled using an idealized Gaussian beam.
- The receiver is assumed to be centred on the transmitted beam.
- Additional optical, atmospheric, and detector efficiency is represented by a constant factor of 0.1.
- Atmospheric turbulence and time-varying weather conditions are not explicitly simulated.
- Pointing errors, beam wander, and satellite tracking errors are not included.
- Background photon rates are represented using a simplified constant probability.
- The QKD model uses approximate single-photon yield and error expressions.
- Finite-key statistical effects are not included.
- Relativistic and Doppler-related frequency shifts are not modelled.
- Interplanetary distances are treated as fixed reference values.
- Planetary motion, changing line-of-sight geometry, and solar conjunction effects are not included.
- The deep-space photon-budget calculation is a theoretical extrapolation of the optical link model, not a validated mission communication system.

These assumptions should be considered when interpreting the numerical predictions.

## 14. Future Research Directions

Potential extensions include:

### Quantum Communication

- Implement complete decoy-state BB84 parameter estimation.
- Investigate entanglement-based quantum key distribution.
- Compare BB84 with alternative quantum communication protocols.
- Incorporate quantum channel noise and realistic detector models.
- Investigate quantum repeaters and quantum memory requirements.

### Satellite and Space Systems

- Model LEO, MEO, and GEO satellite configurations.
- Include satellite orbital motion and time-dependent link geometry.
- Investigate pointing, acquisition, and tracking errors.
- Introduce adaptive optics and atmospheric turbulence models.
- Study inter-satellite optical communication architectures.

### Deep-Space Communication

- Investigate Earth–Moon and Earth–Mars quantum communication scenarios.
- Incorporate planetary ephemerides and time-varying distances.
- Model solar background radiation and solar conjunction constraints.
- Compare different optical wavelengths and telescope configurations.
- Investigate photon-efficient communication protocols for extreme link losses.

### Quantum Astronomy

- Explore quantum-enhanced optical interferometry.
- Investigate entanglement distribution between separated astronomical observatories.
- Study quantum-assisted astronomical sensing.
- Investigate distributed quantum optical networks for space-based observatories.

## Research Significance

This project connects quantum information science, optical engineering, photonics, and space systems through a computational investigation of satellite and deep-space optical communication.

By combining Gaussian beam propagation, aperture-dependent transmission efficiency, approximate quantum key-rate modelling, and interplanetary photon-budget calculations, the implementation explores important physical constraints affecting future space-based quantum communication networks.

It provides a foundation for further investigations into satellite QKD, deep-space optical links, and quantum-enabled space science.

## Author

**Srikanth Shanmugam**

Quantum Technologies | Computational Physics | Photonics | Space Science

- GitHub: https://github.com/srikth
- Portfolio: https://srikth.github.io

---

**Project status:** Completed computational implementation with Gaussian beam propagation, aperture-dependent optical transmission, LEO satellite QKD modelling, approximate decoy-state BB84 key-rate estimation, and deep-space photon-budget analysis.

**Scientific qualification:** Results are numerical predictions under simplified theoretical assumptions. They do not represent experimental demonstrations or validated operational quantum links.
