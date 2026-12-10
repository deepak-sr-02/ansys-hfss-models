# Ansys HFSS Models

Ansys HFSS electromagnetic simulation models and Python automation scripts (ScriptEnv) built in Ansys Electronics Desktop Student 2025 R2.

## 1. 2.4 GHz Inset-Fed Microstrip Patch Antenna (Microstrip_Patch_Antenna.aedt)
- FR4_epoxy substrate (60 x 60 x 1.6 mm), inset-fed patch (29.4 x 38 mm), 50 ohm Lumped Port, Radiation boundary
- S11 (-20.58 dB at 2.38 GHz), 3D Polar Plot (ETotal), Broadside Gain (2.99 dB), E/H-plane patterns, and Mag_E wave animation

![Microstrip Patch Antenna E-Field](images/patch_antenna_e_field.png)

![Microstrip Patch Antenna Wave Animation](images/patch_antenna_wave_animation.gif)

## 2. 10 GHz X-Band E-Plane Tee Waveguide (E_Plane_Tee_XBand_10GHz.aedt)
- 15 x 7.5 mm rectangular waveguide E-plane Tee with 3 Wave Ports (Zpi integration lines)
- 10 GHz solution setup, 8-12 GHz sweep, S-parameter plot (S11, S21, S31, S33), and Mag_E field overlay
