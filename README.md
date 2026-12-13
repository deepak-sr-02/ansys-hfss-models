# Ansys HFSS Models

Electromagnetic simulation models and Python automation scripts (`ScriptEnv`) built in **Ansys Electronics Desktop Student 2025 R2 (HFSS)**.

---

## 1. 2.4 GHz Inset-Fed Microstrip Patch Antenna (`Microstrip_Patch_Antenna.aedt`)

A 2.4 GHz rectangular microstrip patch antenna on an FR4 substrate using an inset-fed 50 Ω microstrip transmission line for impedance matching.

### Design Parameters (`DrivenModal`, units in `mm`)
- **Ground Plane (`ground`):** `60 × 60 mm` at `[-30, -30, 0]`, assigned `PerfE1`
- **Substrate (`substrate`):** `60 × 60 × 1.6 mm` at `[-30, -30, 0]`, material `FR4_epoxy` ($\varepsilon_r = 4.4$)
- **Patch (`patch`):** `29.4 × 38 mm` at `[-14.7, -19, 1.6]`, assigned `PerfE1`
- **Inset Feed:**
  - Microstrip feed line (`feed`): `30 × 3 mm` at `[0, -1.5, 1.6]`
  - Inset cut (`cut`): `-9.5 × 5 mm` at `[14.7, -2.5, 1.6]` (subtracted from `patch`, then united with `feed`)
- **Excitation (`port`):** `3 × -1.6 mm` YZ sheet at `[30, -1.5, 1.6]`, `50 Ω` Lumped Port `1` with integration line from `[30, 0, 0]` to `[30, 0, 1.6]`
- **Radiation Boundary (`Radiation`):** `80 × 80 × 40 mm` `air` box at `[-40, -40, -20]`, assigned `Rad1`
- **Analysis Setup:** `Setup1` at `2.4 GHz` (`20` max passes, `0.02` max $\Delta S$), `Fast` sweep (`1–3 GHz`, `0.02 GHz` step), `Infinite Sphere1` ($\phi: 0^\circ\text{–}360^\circ$, $\theta: 0^\circ\text{–}180^\circ$, $10^\circ$ step)

### Simulated Results
- **Minimum $S_{11}$:** `-20.58 dB` at `2.38 GHz` (**S Parameter Plot 1**)
- **Peak Broadside Gain ($\phi = 0^\circ, \theta = 0^\circ$):** `2.99 dB` at `2.38 GHz` (`2.98 dB` at `2.40 GHz`, **Gain Plot 1**)
- **Radiation & Field Plots:** **rE Plot 1** (3D Polar Plot), **E-Plane Radiation Pattern**, **H-Plane Radiation Pattern**, and **Mag_E1** (`0–8000 V/m`)

![Microstrip Patch Antenna E-Field](images/patch_antenna_e_field.png)

![Microstrip Patch Antenna Wave Animation](images/patch_antenna_wave_animation.gif)

---

## 2. 10 GHz X-Band E-Plane Tee Waveguide (`E_Plane_Tee_XBand_10GHz.aedt`)

A 3-port rectangular waveguide E-plane Tee junction for 10 GHz X-band operation, where the side arm branches in the plane of the electric field (E-plane).

### Design Parameters (`DrivenModal`, units in `mm`)
- **Main Collinear Arm (`Box1`):** `15 × 40 × 7.5 mm` at `[-7.5, -20, -3.75]` (`vacuum`)
- **E-Plane Branch Arm (`Box2`):** `15 × 7.5 × 20 mm` at `[-7.5, -3.75, 0]`, united with `Box1`
- **Excitations:** 3 Wave Ports (`1`, `2`, `3`) with $Z_{pi}$ E-field integration lines
- **Analysis Setup:** `Setup1` at `10 GHz` (`15` max passes, `0.02` max $\Delta S$) with `Fast` sweep (`8–12 GHz`, `0.05 GHz` step)
- **Plots:** **S Parameter Plot 1** (`dB(S(1,1))`, `dB(S(2,1))`, `dB(S(3,1))`, `dB(S(3,3))` vs. `Freq`) and **Mag_E1** at `10 GHz`

![10 GHz X-Band E-Plane Tee](images/e_plane_tee_10ghz.png)

---

## 3. Automation Scripts (`scripts/`)
- `build_patch_antenna.py` — Builds the 2.4 GHz inset-fed patch antenna geometry, boundaries, port, and setup
- `simulate_and_plot.py` — Runs `AnalyzeAll` and generates S11, 3D polar, and gain plots
- `generate_wave_animation.py` — Sweeps `Mag_E1` phase (`0°–340°`), exports frames, and builds the animated GIF
- `build_e_plane_tee.py` — Builds, simulates, and plots the 10 GHz X-band E-plane Tee waveguide
