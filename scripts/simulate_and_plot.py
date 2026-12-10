import os
import sys

sys.path.append(r"C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM\PythonFiles\DesktopPlugin")
import ScriptEnv

PROJECT_SAVE_PATH = r"C:\Users\deepa\Desktop\Microstrip_Patch_Antenna.aedt"

def main():
    ScriptEnv.Connect(50052)
    oProject = oDesktop.GetActiveProject()
    oDesign = oProject.SetActiveDesign("HFSSDesign1")

    print("Starting AnalyzeAll...", flush=True)
    oDesign.AnalyzeAll()
    print("AnalyzeAll completed!", flush=True)

    oReport = oDesign.GetModule("ReportSetup")
    existing_reports = list(oReport.GetAllReportNames())
    for rname in existing_reports:
        oReport.DeleteReports([rname])

    # 1. S Parameter Plot 1: dB(S(1,1)) vs Freq
    oReport.CreateReport(
        "S Parameter Plot 1",
        "Modal Solution Data",
        "Rectangular Plot",
        "Setup1 : Sweep",
        ["Domain:=", "Sweep"],
        ["Freq:=", ["All"]],
        ["X Component:=", "Freq", "Y Component:=", ["dB(S(1,1))"]],
    )
    print("Created S Parameter Plot 1", flush=True)

    # Export S11 data to inspect resonant frequency and min S11
    csv_path = r"C:\Users\deepa\.gemini\antigravity\brain\7fc2812f-638e-41b9-84c0-4de790d4e297\scratch\s11.csv"
    oReport.ExportToFile("S Parameter Plot 1", csv_path, False)
    with open(csv_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = [ln.strip() for ln in f.readlines() if ln.strip()]
    best_freq, best_s11 = None, 1e9
    for ln in lines[1:]:
        parts = ln.split(",")
        if len(parts) >= 2:
            try:
                freq_val = float(parts[0])
                s11_val = float(parts[1])
                if s11_val < best_s11:
                    best_s11 = s11_val
                    best_freq = freq_val
            except ValueError:
                pass
    print(f"Minimum S11: {best_s11:.4f} dB at {best_freq} GHz", flush=True)

    # 2. 3D Polar Plot of rETotal at 2.4 GHz (Setup1 : LastAdaptive)
    oReport.CreateReport(
        "rE Plot 1",
        "Far Fields",
        "3D Polar Plot",
        "Setup1 : LastAdaptive",
        ["Context:=", "Infinite Sphere1"],
        [
            "Phi:=", ["All"],
            "Theta:=", ["All"],
            "Freq:=", ["2.4GHz"],
        ],
        [
            "Phi Component:=", "Phi",
            "Theta Component:=", "Theta",
            "Mag Component:=", ["rETotal"],
        ],
    )
    print("Created rE Plot 1 (3D Polar Plot)", flush=True)

    # 3. Gain vs Frequency Plot at Phi=0deg, Theta=0deg (Setup1 : Sweep)
    try:
        oReport.CreateReport(
            "Gain Plot 1",
            "Far Fields",
            "Rectangular Plot",
            "Setup1 : Sweep",
            ["Context:=", "Infinite Sphere1"],
            [
                "Freq:=", ["All"],
                "Phi:=", ["0deg"],
                "Theta:=", ["0deg"],
            ],
            [
                "X Component:=", "Freq",
                "Y Component:=", ["dB(GainTotal)"],
            ],
        )
        print("Created Gain Plot 1", flush=True)
    except Exception as e:
        print("Gain Plot 1 note:", e, flush=True)

    oProject.SaveAs(PROJECT_SAVE_PATH, True)
    print("Saved solved project to:", PROJECT_SAVE_PATH, flush=True)

    ScriptEnv.Release()
    os._exit(0)

if __name__ == "__main__":
    main()
