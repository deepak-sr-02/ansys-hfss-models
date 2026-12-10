import os
import sys
from PIL import Image

sys.path.append(r"C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM\PythonFiles\DesktopPlugin")
import ScriptEnv

PROJECT_SAVE_PATH = r"C:\Users\deepa\Desktop\Microstrip_Patch_Antenna.aedt"
FRAMES_DIR = r"C:\Users\deepa\.gemini\antigravity\brain\7fc2812f-638e-41b9-84c0-4de790d4e297\scratch\anim_frames"
GIF_PATH = r"C:\Users\deepa\.gemini\antigravity\brain\7fc2812f-638e-41b9-84c0-4de790d4e297\e_wave_animation.gif"

def main():
    os.makedirs(FRAMES_DIR, exist_ok=True)
    ScriptEnv.Connect(50052)
    oProject = oDesktop.GetActiveProject()
    oDesign = oProject.SetActiveDesign("HFSSDesign1")
    oEditor = oDesign.SetActiveEditor("3D Modeler")
    oFields = oDesign.GetModule("FieldsReporter")
    oReport = oDesign.GetModule("ReportSetup")

    # Add E-Plane and H-Plane radiation patterns if not yet present
    existing_reports = set(oReport.GetAllReportNames())
    if "E-Plane Radiation Pattern" not in existing_reports:
        oReport.CreateReport(
            "E-Plane Radiation Pattern", "Far Fields", "Radiation Pattern", "Setup1 : LastAdaptive",
            ["Context:=", "Infinite Sphere1"],
            ["Theta:=", ["All"], "Phi:=", ["0deg"], "Freq:=", ["2.4GHz"]],
            ["Ang Component:=", "Theta", "Mag Component:=", ["rETotal"]],
        )
    if "H-Plane Radiation Pattern" not in existing_reports:
        oReport.CreateReport(
            "H-Plane Radiation Pattern", "Far Fields", "Radiation Pattern", "Setup1 : LastAdaptive",
            ["Context:=", "Infinite Sphere1"],
            ["Theta:=", ["All"], "Phi:=", ["90deg"], "Freq:=", ["2.4GHz"]],
            ["Ang Component:=", "Theta", "Mag Component:=", ["rETotal"]],
        )

    oEditor.FitAll()
    ch = oFields.GetChildObject("Mag_E1")

    frames = []
    phases = list(range(0, 360, 20))
    for idx, deg in enumerate(phases):
        ch.SetPropValue("Phase", f"{deg}deg")
        frame_path = os.path.join(FRAMES_DIR, f"frame_{idx:02d}.png")
        oEditor.ExportModelImageToFile(
            frame_path, 960, 720,
            [
                "NAME:SaveImageParams",
                "ShowAxis:=", "True",
                "ShowGrid:=", "False",
                "ShowRuler:=", "True",
                "ShowRegion:=", "Default",
                "Selections:=", "",
                "FieldPlotSelections:=", "Mag_E1",
            ],
        )
        frames.append(Image.open(frame_path).convert("RGB"))
        print(f"Rendered phase {deg}deg", flush=True)

    # Save animated GIF
    frames[0].save(
        GIF_PATH,
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0,
    )
    print("Saved animated GIF:", GIF_PATH, "size:", os.path.getsize(GIF_PATH), flush=True)

    # Run one extra live cycle in the open AEDT window and reset to 0deg
    for deg in phases:
        ch.SetPropValue("Phase", f"{deg}deg")
    ch.SetPropValue("Phase", "0deg")

    oProject.SaveAs(PROJECT_SAVE_PATH, True)
    print("Reports:", list(oReport.GetAllReportNames()), flush=True)
    print("Field plots:", list(oFields.GetFieldPlotNames()), flush=True)
    print("Saved final project:", PROJECT_SAVE_PATH, flush=True)

    ScriptEnv.Release()
    os._exit(0)

if __name__ == "__main__":
    main()
