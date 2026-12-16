# Ansys HFSS Models

Electromagnetic simulation models, plots, and Python automation scripts (`ScriptEnv`) built in **Ansys Electronics Desktop Student 2025 R2 (HFSS)**.

---

## Part A: X-Band WR-90 E-Plane Tee Junction (`E_Plane_Tee_XBand_10GHz.aedt`)

A 3-port rectangular waveguide E-plane Tee junction designed for X-band (`8–12 GHz`, center `10 GHz`) using standard **WR-90** waveguide dimensions (`a = 22.86 mm`, `b = 10.16 mm`), giving a dominant $\text{TE}_{10}$ cutoff frequency of $f_c = \frac{c}{2a} \approx 6.56\text{ GHz}$.

### Design Parameters (`DrivenModal`, units in `mm`)
- **Main Collinear Arm (`MainArm`):** `22.86 × 60 × 10.16 mm` at `[-11.43, -30, -5.08]` (`vacuum`)
- **E-Plane Branch Arm (`BranchArm`):** `22.86 × 10.16 × 30 mm` at `[-11.43, -5.08, 0]`, united with `MainArm`
- **Excitations:** 3 Wave Ports (`1`, `2`, `3`) with $Z_{pi}$ E-field integration lines (`-5.08 mm` to `+5.08 mm`)
- **Analysis Setup:** `Setup1` at `10 GHz` (`15` max passes, `0.02` max $\Delta S$) with `Fast` sweep (`8–12 GHz`, `0.05 GHz` step)

### Theoretical vs. Simulated S-Parameters at `10 GHz`
| Parameter | Ideal Lossless Theory (dB) | Simulated HFSS (10 GHz) |
| --- | --- | --- |
| $\|S_{11}\|$ | `-6.02 dB` | `-11.40 dB` |
| $\|S_{22}\|$ | `-6.02 dB` | `-11.47 dB` |
| $\|S_{21}\|$ | `-6.02 dB` | `-2.71 dB` |
| $\|S_{31}\|$ | `-3.01 dB` | `-4.07 dB` |
| $\|S_{33}\|$ | `-\infty dB` (matched) | `-6.65 dB` (uncompensated junction) |

### Part A Plots & Field Pattern
![10 GHz X-Band WR-90 E-Plane Tee Mag_E](images/e_plane_tee_10ghz.png)

![WR-90 E-Plane Tee S-Parameters](images/e_plane_tee_s_params.png)

![WR-90 E-Plane Tee Phase Split](images/e_plane_tee_phase_split.png)

---

## Part B: 2.4 GHz 4-Element Microstrip Patch Antenna Array & Beam-Scanning (`Patch_Array_4Elem_BeamScan.aedt`)

A 4-element ($1 \times 4$) linear inset-fed microstrip patch antenna array operating at `2.4 GHz` on a `1.6 mm` FR4 substrate, demonstrating electronic beam-scanning via progressive phase shift $\Delta\phi$.

### Design Parameters (`DrivenModal`, units in `mm`)
- **Ground Plane (`ground`):** `60 × 250 mm` at `[-30, -125, 0]`, assigned `PerfE1`
- **Substrate (`substrate`):** `60 × 250 × 1.6 mm` at `[-30, -125, 0]`, material `FR4_epoxy` ($\varepsilon_r = 4.4$)
- **4 Patch Elements (`patch_1`..`patch_4`):** `29.4 × 38 mm` with inset cut (`-9.5 × 5 mm`) and `30 × 3 mm` `feed`, spaced along Y at $d = 62.5\text{ mm}$ ($0.5\lambda_0$ at `2.4 GHz`: `y = -93.75, -31.25, +31.25, +93.75 mm`), assigned `PerfE1`
- **Excitations:** 4 Lumped Ports (`1`..`4`, `50 Ω`) at `X = 30 mm`
- **Radiation Boundary (`Radiation`):** `130 × 320 × 70 mm` `air` box at `[-65, -160, -35]` ($\ge \lambda_0/4$ clearance on all sides), assigned `Rad1`
- **Analysis Setup:** `Setup1` at `2.4 GHz` (`BasisOrder = 2`, `10` max passes), `Fast` sweep (`1.8–3.0 GHz`, `0.02 GHz` step), `Infinite Sphere1` ($\theta: -180^\circ\text{–}180^\circ$ step $2^\circ$, $\phi: 0^\circ\text{–}360^\circ$ step $5^\circ$)

### Part B Array Geometry, S-Parameters & Beam-Scanning Plots
![4-Element Patch Array 3D Model](images/patch_array_3d_model.png)

![4-Element Patch Array S-Parameters](images/patch_array_s_params.png)

#### Beam-Scanning Demonstration ($\phi = 90^\circ$ Array Plane at `2.4 GHz`)
- **Broadside ($\Delta\phi = 0^\circ$):** `0°, 0°, 0°, 0°` ($\theta_0 = 0^\circ$)
- **Steered ($\Delta\phi = 45^\circ$):** `0°, 45°, 90°, 135°` ($\theta_0 \approx 14.5^\circ$)
- **Steered ($\Delta\phi = 90^\circ$):** `0°, 90°, 180°, 270°` ($\theta_0 \approx 30^\circ$)

![Radiation Pattern Broadside 0 deg](images/patch_array_pattern_0deg.png)

![Radiation Pattern Scanned 45 deg](images/patch_array_pattern_45deg.png)

![Radiation Pattern Scanned 90 deg](images/patch_array_pattern_90deg.png)

![3D Polar Gain Broadside](images/patch_array_3d_gain_0deg.png)

![3D Polar Gain Scanned 90 deg](images/patch_array_3d_gain_90deg.png)

---

## Single-Element Reference (`Microstrip_Patch_Antenna.aedt`)
Includes the single-element 2.4 GHz inset-fed patch model (`60 × 60 × 1.6 mm` FR4, `S11 = -20.58 dB` at `2.38 GHz`, `Gain = 2.99 dB`) and `Mag_E` wave propagation animation:

![Microstrip Patch Antenna E-Field](images/patch_antenna_e_field.png)

![Microstrip Patch Antenna Wave Animation](images/patch_antenna_wave_animation.gif)

---

## Automation Scripts (`scripts/`)
- `build_e_plane_tee.py` — Builds, simulates, and exports plots for the WR-90 X-band E-plane Tee (with `S22`, phase split, and Port 3 `Mag_E`)
- `build_patch_array_4elem.py` — Builds, simulates, and exports S-parameters, 3D polar gain, and beam-scanning patterns for the 4-element 2.4 GHz patch array
- `build_patch_antenna.py` / `simulate_and_plot.py` / `generate_wave_animation.py` — Single-element 2.4 GHz patch antenna and `Mag_E` wave animation scripts
- `export_video_assets.py` / `render_videos.py` — Exports HFSS animation frames and renders 40-second subtitled MP4 simulation videos

## Simulation Videos (`videos/`)
- [Part A — X-Band WR-90 E-Plane Tee (10 GHz, 40s)](videos/Part_A_WR90_E_Plane_Tee_10GHz.mp4)
- [Part B — 2.4 GHz 4-Element Patch Array & Beam-Scanning (40s)](videos/Part_B_4Elem_Patch_Array_BeamScan.mp4)
