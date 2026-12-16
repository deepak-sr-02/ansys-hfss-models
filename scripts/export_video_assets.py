import os
import sys

sys.path.append(r"C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM\PythonFiles\DesktopPlugin")
import ScriptEnv

OUT_DIR = r"C:\Users\deepa\.gemini\antigravity\brain\7fc2812f-638e-41b9-84c0-4de790d4e297\scratch\video_assets"

def main():
    os.makedirs(os.path.join(OUT_DIR, "part_a_frames"), exist_ok=True)
    ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")

    # 1. Part A: E-Plane Tee geometry + 18-frame Mag_E wave animation
    oProjA = oDesktop.OpenProject(r"C:\Users\deepa\Desktop\ansys-hfss-models\E_Plane_Tee_XBand_10GHz.aedt")
    oDesA = oProjA.SetActiveDesign("HFSSDesign1")
    oEdA = oDesA.SetActiveEditor("3D Modeler")
    oFieldsA = oDesA.GetModule("FieldsReporter")
    oEdA.FitAll()

    oEdA.ExportModelImageToFile(
        os.path.join(OUT_DIR, "e_plane_tee_geom.png"), 1280, 720,
        ["NAME:SaveImageParams", "ShowAxis:=", "True", "ShowGrid:=", "False", "ShowRuler:=", "True", "ShowRegion:=", "Default", "Selections:=", "", "FieldPlotSelections:=", ""]
    )

    ch = oFieldsA.GetChildObject("Mag_E1")
    for idx, deg in enumerate(range(0, 360, 20)):
        ch.SetPropValue("Phase", f"{deg}deg")
        oEdA.ExportModelImageToFile(
            os.path.join(OUT_DIR, "part_a_frames", f"frame_{idx:02d}.png"), 1280, 720,
            ["NAME:SaveImageParams", "ShowAxis:=", "True", "ShowGrid:=", "False", "ShowRuler:=", "True", "ShowRegion:=", "Default", "Selections:=", "", "FieldPlotSelections:=", "Mag_E1"]
        )
        print(f"Part A frame {idx:02d} ({deg}deg)", flush=True)
    ch.SetPropValue("Phase", "0deg")
    oDesktop.CloseProject("E_Plane_Tee_XBand_10GHz")

    # 2. Part B: Export S-parameter and Gain CSVs to quote exact numbers in subtitles
    oProjB = oDesktop.OpenProject(r"C:\Users\deepa\Desktop\ansys-hfss-models\Patch_Array_4Elem_BeamScan.aedt")
    oDesB = oProjB.SetActiveDesign("HFSSDesign1")
    oRepB = oDesB.GetModule("ReportSetup")
    oRepB.ExportToFile("S Parameter Plot 1", os.path.join(OUT_DIR, "part_b_s_params.csv"), False)
    oRepB.ExportToFile("Radiation Pattern Principal Planes", os.path.join(OUT_DIR, "part_b_pattern_90deg.csv"), False)
    oDesktop.CloseProject("Patch_Array_4Elem_BeamScan")

    ScriptEnv.Shutdown()
    os._exit(0)

if __name__ == "__main__":
    main()
