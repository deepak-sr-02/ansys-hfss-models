import os
import sys

sys.path.append(r"C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM\PythonFiles\DesktopPlugin")
import ScriptEnv

PROJECT_PATH = r"C:\Users\deepa\Desktop\ansys-hfss-models\Patch_Array_4Elem_BeamScan.aedt"
IMG_DIR = r"C:\Users\deepa\Desktop\ansys-hfss-models\images"

def main():
    os.makedirs(IMG_DIR, exist_ok=True)
    ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
    oProject = oDesktop.NewProject()
    oDesign = oProject.InsertDesign("HFSS", "HFSSDesign1", "DrivenModal", "")
    oDesign.SetSolutionType("DrivenModal", False)
    oEditor = oDesign.SetActiveEditor("3D Modeler")
    oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

    # 1. Ground plane: 60 x 250 mm at [-30, -125, 0]
    oEditor.CreateRectangle(
        ["NAME:RectangleParameters", "IsCovered:=", True, "XStart:=", "-30mm", "YStart:=", "-125mm", "ZStart:=", "0mm", "Width:=", "60mm", "Height:=", "250mm", "WhichAxis:=", "Z"],
        ["NAME:Attributes", "Name:=", "ground", "Flags:=", "", "Color:=", "(143 175 143)", "Transparency:=", 0, "PartCoordinateSystem:=", "Global", "UDMId:=", "", "MaterialValue:=", "\"vacuum\"", "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True, "ShellElement:=", False, "ShellElementThickness:=", "0mm", "ReferenceTemperature:=", "20cel", "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False, "IsLightweight:=", False],
    )

    # 2. FR4_epoxy substrate: 60 x 250 x 1.6 mm at [-30, -125, 0]
    oEditor.CreateBox(
        ["NAME:BoxParameters", "XPosition:=", "-30mm", "YPosition:=", "-125mm", "ZPosition:=", "0mm", "XSize:=", "60mm", "YSize:=", "250mm", "ZSize:=", "1.6mm"],
        ["NAME:Attributes", "Name:=", "substrate", "Flags:=", "", "Color:=", "(143 175 143)", "Transparency:=", 0.2, "PartCoordinateSystem:=", "Global", "UDMId:=", "", "MaterialValue:=", "\"FR4_epoxy\"", "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True, "ShellElement:=", False, "ShellElementThickness:=", "0mm", "ReferenceTemperature:=", "20cel", "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False, "IsLightweight:=", False],
    )

    # 3. 4-Element Linear Array along Y (d = 62.5 mm = 0.5*lambda0 at 2.4 GHz)
    y_centers = [-93.75, -31.25, 31.25, 93.75]
    patch_names = []
    port_names = []

    for i, yc in enumerate(y_centers, start=1):
        pname = f"patch_{i}"
        fname = f"feed_{i}"
        cname = f"cut_{i}"
        ptname = f"port_{i}"

        oEditor.CreateRectangle(
            ["NAME:RectangleParameters", "IsCovered:=", True, "XStart:=", "-14.7mm", "YStart:=", f"{yc - 19.0}mm", "ZStart:=", "1.6mm", "Width:=", "29.4mm", "Height:=", "38mm", "WhichAxis:=", "Z"],
            ["NAME:Attributes", "Name:=", pname, "Flags:=", "", "Color:=", "(255 128 0)", "Transparency:=", 0, "PartCoordinateSystem:=", "Global", "UDMId:=", "", "MaterialValue:=", "\"vacuum\"", "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True, "ShellElement:=", False, "ShellElementThickness:=", "0mm", "ReferenceTemperature:=", "20cel", "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False, "IsLightweight:=", False],
        )
        oEditor.CreateRectangle(
            ["NAME:RectangleParameters", "IsCovered:=", True, "XStart:=", "0mm", "YStart:=", f"{yc - 1.5}mm", "ZStart:=", "1.6mm", "Width:=", "30mm", "Height:=", "3mm", "WhichAxis:=", "Z"],
            ["NAME:Attributes", "Name:=", fname, "Flags:=", "", "Color:=", "(255 128 0)", "Transparency:=", 0, "PartCoordinateSystem:=", "Global", "UDMId:=", "", "MaterialValue:=", "\"vacuum\"", "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True, "ShellElement:=", False, "ShellElementThickness:=", "0mm", "ReferenceTemperature:=", "20cel", "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False, "IsLightweight:=", False],
        )
        oEditor.CreateRectangle(
            ["NAME:RectangleParameters", "IsCovered:=", True, "XStart:=", "14.7mm", "YStart:=", f"{yc - 2.5}mm", "ZStart:=", "1.6mm", "Width:=", "-9.5mm", "Height:=", "5mm", "WhichAxis:=", "Z"],
            ["NAME:Attributes", "Name:=", cname, "Flags:=", "", "Color:=", "(143 175 143)", "Transparency:=", 0, "PartCoordinateSystem:=", "Global", "UDMId:=", "", "MaterialValue:=", "\"vacuum\"", "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True, "ShellElement:=", False, "ShellElementThickness:=", "0mm", "ReferenceTemperature:=", "20cel", "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False, "IsLightweight:=", False],
        )
        oEditor.Subtract(
            ["NAME:Selections", "Blank Parts:=", pname, "Tool Parts:=", cname],
            ["NAME:SubtractParameters", "KeepOriginals:=", False],
        )
        oEditor.Unite(
            ["NAME:Selections", "Selections:=", f"{pname},{fname}"],
            ["NAME:UniteParameters", "KeepOriginals:=", False],
        )
        oEditor.CreateRectangle(
            ["NAME:RectangleParameters", "IsCovered:=", True, "XStart:=", "30mm", "YStart:=", f"{yc - 1.5}mm", "ZStart:=", "1.6mm", "Width:=", "3mm", "Height:=", "-1.6mm", "WhichAxis:=", "X"],
            ["NAME:Attributes", "Name:=", ptname, "Flags:=", "", "Color:=", "(255 0 255)", "Transparency:=", 0, "PartCoordinateSystem:=", "Global", "UDMId:=", "", "MaterialValue:=", "\"vacuum\"", "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True, "ShellElement:=", False, "ShellElementThickness:=", "0mm", "ReferenceTemperature:=", "20cel", "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False, "IsLightweight:=", False],
        )
        patch_names.append(pname)
        port_names.append((ptname, yc))

    print("Created 4-element patch array", flush=True)

    # 4. Radiation air box: 130 x 320 x 70 mm at [-65, -160, -35] (>= lambda0/4 clearance)
    oEditor.CreateBox(
        ["NAME:BoxParameters", "XPosition:=", "-65mm", "YPosition:=", "-160mm", "ZPosition:=", "-35mm", "XSize:=", "130mm", "YSize:=", "320mm", "ZSize:=", "70mm"],
        ["NAME:Attributes", "Name:=", "Radiation", "Flags:=", "", "Color:=", "(143 175 143)", "Transparency:=", 1, "PartCoordinateSystem:=", "Global", "UDMId:=", "", "MaterialValue:=", "\"air\"", "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True, "ShellElement:=", False, "ShellElementThickness:=", "0mm", "ReferenceTemperature:=", "20cel", "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False, "IsLightweight:=", False],
    )

    oBoundary = oDesign.GetModule("BoundarySetup")
    oBoundary.AssignPerfectE(["NAME:PerfE1", "Objects:=", ["ground"] + patch_names, "InfGroundPlane:=", False])
    oBoundary.AssignRadiation(["NAME:Rad1", "Objects:=", ["Radiation"], "IsFssReference:=", False, "IsForPML:=", False])

    for i, (ptname, yc) in enumerate(port_names, start=1):
        oBoundary.AssignLumpedPort([
            f"NAME:{i}",
            "Objects:=", [ptname],
            "LumpedPortType:=", "Modal",
            "DoDeembed:=", False,
            "ImpedanceType:=", "Impedance",
            ["NAME:Modes", ["NAME:Mode1", "ModeNum:=", 1, "UseIntLine:=", True,
                ["NAME:IntLine", "Start:=", ["30mm", f"{yc}mm", "0mm"], "End:=", ["30mm", f"{yc}mm", "1.6mm"]],
                "AlignmentGroup:=", 0, "CharImp:=", "Zpi", "RenormImp:=", "50ohm"]],
            "ShowReporterFilter:=", False, "ReporterFilter:=", [True], "Impedance:=", "50ohm",
        ])
    print("Assigned boundaries and 4 Lumped Ports", flush=True)

    # 5. Analysis Setup1 at 2.4 GHz + Fast Sweep 1.8-3.0 GHz
    oAnalysis = oDesign.GetModule("AnalysisSetup")
    oAnalysis.InsertSetup(
        "HfssDriven",
        [
            "NAME:Setup1", "SolveType:=", "Single", "Frequency:=", "2.4GHz", "MaxDeltaS:=", 0.02,
            "UseMatrixConv:=", False, "MaximumPasses:=", 10, "MinimumPasses:=", 1, "MinimumConvergedPasses:=", 1,
            "PercentRefinement:=", 25, "IsEnabled:=", True, "BasisOrder:=", 2, "DoLambdaRefine:=", True,
            "DoMaterialLambda:=", True, "SetLambdaTarget:=", False, "Target:=", 0.3333, "UseMaxTetIncrease:=", False,
            "PortAccuracy:=", 2, "UseABCOnPort:=", False, "SetPortMinMaxTri:=", False, "UseDomains:=", False,
            "UseIterativeSolver:=", False, "SaveRadFieldsOnly:=", False, "SaveAnyFields:=", True,
            "IESolverType:=", "Auto", "LambdaTargetForIESolver:=", 0.15, "UseDefaultLambdaTgtForIESolver:=", True,
        ],
    )
    oAnalysis.InsertFrequencySweep(
        "Setup1",
        ["NAME:Sweep", "IsEnabled:=", True, "RangeType:=", "LinearStep", "RangeStart:=", "1.8GHz", "RangeEnd:=", "3.0GHz", "RangeStep:=", "0.02GHz", "Type:=", "Fast", "SaveFields:=", False, "SaveRadFields:=", False, "ExtrapToDC:=", False],
    )

    # 6. Infinite Sphere1: Theta -180..180 step 2deg, Phi 0..360 step 5deg
    oRadField = oDesign.GetModule("RadField")
    oRadField.InsertInfiniteSphereSetup([
        "NAME:Infinite Sphere1", "UseCustomRadiationSurface:=", False, "CSDefinition:=", "Theta-Phi",
        "Polarization:=", "Linear", "ThetaStart:=", "-180deg", "ThetaStop:=", "180deg", "ThetaStep:=", "2deg",
        "PhiStart:=", "0deg", "PhiStop:=", "360deg", "PhiStep:=", "5deg", "UseLocalCS:=", False,
    ])

    oEditor.FitAll()
    oProject.SaveAs(PROJECT_PATH, True)
    print("ValidateDesign:", oDesign.ValidateDesign(), flush=True)
    oEditor.ExportModelImageToFile(
        os.path.join(IMG_DIR, "patch_array_3d_model.png"), 1200, 900,
        ["NAME:SaveImageParams", "ShowAxis:=", "True", "ShowGrid:=", "False", "ShowRuler:=", "True", "ShowRegion:=", "Default", "Selections:=", "", "FieldPlotSelections:=", ""]
    )

    print("Running AnalyzeAll for 4-element array...", flush=True)
    try:
        oDesign.AnalyzeAll()
    except Exception as e:
        print("AnalyzeAll exception:", e, flush=True)
        for m in oDesktop.GetMessages("", "", 2):
            print("MSG:", m, flush=True)
        ScriptEnv.Shutdown()
        os._exit(1)
    print("AnalyzeAll completed!", flush=True)

    oReport = oDesign.GetModule("ReportSetup")
    oReport.CreateReport(
        "S Parameter Plot 1", "Modal Solution Data", "Rectangular Plot", "Setup1 : Sweep",
        ["Domain:=", "Sweep"], ["Freq:=", ["All"]],
        ["X Component:=", "Freq", "Y Component:=", ["dB(S(1,1))", "dB(S(2,2))", "dB(S(2,1))"]],
    )
    oReport.ExportImageToFile("S Parameter Plot 1", os.path.join(IMG_DIR, "patch_array_s_params.png"), 1200, 800)

    oReport.CreateReport(
        "3D Gain Plot", "Far Fields", "3D Polar Plot", "Setup1 : LastAdaptive",
        ["Context:=", "Infinite Sphere1"], ["Phi:=", ["All"], "Theta:=", ["All"], "Freq:=", ["2.4GHz"]],
        ["Phi Component:=", "Phi", "Theta Component:=", "Theta", "Mag Component:=", ["dB(GainTotal)"]],
    )
    oReport.CreateReport(
        "Radiation Pattern Principal Planes", "Far Fields", "Radiation Pattern", "Setup1 : LastAdaptive",
        ["Context:=", "Infinite Sphere1"], ["Theta:=", ["All"], "Phi:=", ["0deg", "90deg"], "Freq:=", ["2.4GHz"]],
        ["Ang Component:=", "Theta", "Mag Component:=", ["dB(GainTotal)"]],
    )

    # Beam-scanning via EditSources
    oSolutions = oDesign.GetModule("Solutions")
    scan_cases = [
        ("0deg", [0, 0, 0, 0]),
        ("45deg", [0, 45, 90, 135]),
        ("90deg", [0, 90, 180, 270]),
    ]
    for label, phases in scan_cases:
        oSolutions.EditSources([
            ["IncludePortPostProcessing:=", False, "SpecifySystemPower:=", False],
            ["Name:=", "1:1", "Magnitude:=", "1W", "Phase:=", f"{phases[0]}deg"],
            ["Name:=", "2:1", "Magnitude:=", "1W", "Phase:=", f"{phases[1]}deg"],
            ["Name:=", "3:1", "Magnitude:=", "1W", "Phase:=", f"{phases[2]}deg"],
            ["Name:=", "4:1", "Magnitude:=", "1W", "Phase:=", f"{phases[3]}deg"],
        ])
        oReport.ExportImageToFile("Radiation Pattern Principal Planes", os.path.join(IMG_DIR, f"patch_array_pattern_{label}.png"), 1200, 800)
        if label in ("0deg", "90deg"):
            oReport.ExportImageToFile("3D Gain Plot", os.path.join(IMG_DIR, f"patch_array_3d_gain_{label}.png"), 1200, 800)

    oProject.SaveAs(PROJECT_PATH, True)
    print("Saved 4-element array project and beam-scanning plots!", flush=True)

    ScriptEnv.Shutdown()
    os._exit(0)

if __name__ == "__main__":
    main()
