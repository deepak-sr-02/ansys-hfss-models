import os
import sys

sys.path.append(r"C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM\PythonFiles\DesktopPlugin")
import ScriptEnv

PROJECT_PATH = r"C:\Users\deepa\Desktop\ansys-hfss-models\E_Plane_Tee_XBand_10GHz.aedt"
IMG_DIR = r"C:\Users\deepa\Desktop\ansys-hfss-models\images"

def main():
    os.makedirs(IMG_DIR, exist_ok=True)
    ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
    oProject = oDesktop.NewProject()
    oDesign = oProject.InsertDesign("HFSS", "HFSSDesign1", "DrivenModal", "")
    oDesign.SetSolutionType("DrivenModal", False)
    oEditor = oDesign.SetActiveEditor("3D Modeler")
    oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

    # Standard X-band WR-90 dimensions: a = 22.86 mm, b = 10.16 mm (fc = 6.56 GHz)
    # 1. Main collinear arm along Y: [-11.43, -30, -5.08], 22.86 x 60 x 10.16 mm
    oEditor.CreateBox(
        [
            "NAME:BoxParameters",
            "XPosition:=", "-11.43mm",
            "YPosition:=", "-30mm",
            "ZPosition:=", "-5.08mm",
            "XSize:=", "22.86mm",
            "YSize:=", "60mm",
            "ZSize:=", "10.16mm",
        ],
        [
            "NAME:Attributes",
            "Name:=", "MainArm",
            "Flags:=", "",
            "Color:=", "(143 175 143)",
            "Transparency:=", 0.4,
            "PartCoordinateSystem:=", "Global",
            "UDMId:=", "",
            "MaterialValue:=", "\"vacuum\"",
            "SurfaceMaterialValue:=", "\"\"",
            "SolveInside:=", True,
            "ShellElement:=", False,
            "ShellElementThickness:=", "0mm",
            "ReferenceTemperature:=", "20cel",
            "IsMaterialEditable:=", True,
            "UseMaterialAppearance:=", False,
            "IsLightweight:=", False,
        ],
    )

    # 2. E-plane branch arm along +Z: [-11.43, -5.08, 0], 22.86 x 10.16 x 30 mm
    oEditor.CreateBox(
        [
            "NAME:BoxParameters",
            "XPosition:=", "-11.43mm",
            "YPosition:=", "-5.08mm",
            "ZPosition:=", "0mm",
            "XSize:=", "22.86mm",
            "YSize:=", "10.16mm",
            "ZSize:=", "30mm",
        ],
        [
            "NAME:Attributes",
            "Name:=", "BranchArm",
            "Flags:=", "",
            "Color:=", "(143 175 143)",
            "Transparency:=", 0.4,
            "PartCoordinateSystem:=", "Global",
            "UDMId:=", "",
            "MaterialValue:=", "\"vacuum\"",
            "SurfaceMaterialValue:=", "\"\"",
            "SolveInside:=", True,
            "ShellElement:=", False,
            "ShellElementThickness:=", "0mm",
            "ReferenceTemperature:=", "20cel",
            "IsMaterialEditable:=", True,
            "UseMaterialAppearance:=", False,
            "IsLightweight:=", False,
        ],
    )

    oEditor.Unite(
        ["NAME:Selections", "Selections:=", "MainArm,BranchArm"],
        ["NAME:UniteParameters", "KeepOriginals:=", False],
    )
    print("Created WR-90 E-Plane Tee (22.86 x 10.16 mm)", flush=True)

    f_port1 = oEditor.GetFaceByPosition([
        "NAME:FaceParameters", "BodyName:=", "MainArm",
        "XPosition:=", "0mm", "YPosition:=", "-30mm", "ZPosition:=", "0mm"
    ])
    f_port2 = oEditor.GetFaceByPosition([
        "NAME:FaceParameters", "BodyName:=", "MainArm",
        "XPosition:=", "0mm", "YPosition:=", "30mm", "ZPosition:=", "0mm"
    ])
    f_port3 = oEditor.GetFaceByPosition([
        "NAME:FaceParameters", "BodyName:=", "MainArm",
        "XPosition:=", "0mm", "YPosition:=", "0mm", "ZPosition:=", "30mm"
    ])

    oBoundary = oDesign.GetModule("BoundarySetup")
    oBoundary.AssignWavePort([
        "NAME:1",
        "Faces:=", [int(f_port1)],
        "NumModes:=", 1,
        "UseLineModeAlignment:=", False,
        "DoDeembed:=", False,
        "RenormalizeAllTerminals:=", True,
        ["NAME:Modes", ["NAME:Mode1", "ModeNum:=", 1, "UseIntLine:=", True,
            ["NAME:IntLine", "Start:=", ["0mm", "-30mm", "-5.08mm"], "End:=", ["0mm", "-30mm", "5.08mm"]],
            "AlignmentGroup:=", 0, "CharImp:=", "Zpi"]],
        "ShowReporterFilter:=", False, "ReporterFilter:=", [True], "UseAnalyticAlignment:=", False,
    ])
    oBoundary.AssignWavePort([
        "NAME:2",
        "Faces:=", [int(f_port2)],
        "NumModes:=", 1,
        "UseLineModeAlignment:=", False,
        "DoDeembed:=", False,
        "RenormalizeAllTerminals:=", True,
        ["NAME:Modes", ["NAME:Mode1", "ModeNum:=", 1, "UseIntLine:=", True,
            ["NAME:IntLine", "Start:=", ["0mm", "30mm", "-5.08mm"], "End:=", ["0mm", "30mm", "5.08mm"]],
            "AlignmentGroup:=", 0, "CharImp:=", "Zpi"]],
        "ShowReporterFilter:=", False, "ReporterFilter:=", [True], "UseAnalyticAlignment:=", False,
    ])
    oBoundary.AssignWavePort([
        "NAME:3",
        "Faces:=", [int(f_port3)],
        "NumModes:=", 1,
        "UseLineModeAlignment:=", False,
        "DoDeembed:=", False,
        "RenormalizeAllTerminals:=", True,
        ["NAME:Modes", ["NAME:Mode1", "ModeNum:=", 1, "UseIntLine:=", True,
            ["NAME:IntLine", "Start:=", ["0mm", "-5.08mm", "30mm"], "End:=", ["0mm", "5.08mm", "30mm"]],
            "AlignmentGroup:=", 0, "CharImp:=", "Zpi"]],
        "ShowReporterFilter:=", False, "ReporterFilter:=", [True], "UseAnalyticAlignment:=", False,
    ])
    print("Assigned Wave Ports 1, 2, 3", flush=True)

    oAnalysis = oDesign.GetModule("AnalysisSetup")
    oAnalysis.InsertSetup(
        "HfssDriven",
        [
            "NAME:Setup1",
            "SolveType:=", "Single",
            "Frequency:=", "10GHz",
            "MaxDeltaS:=", 0.02,
            "UseMatrixConv:=", False,
            "MaximumPasses:=", 15,
            "MinimumPasses:=", 1,
            "MinimumConvergedPasses:=", 1,
            "PercentRefinement:=", 30,
            "IsEnabled:=", True,
            "BasisOrder:=", 1,
            "DoLambdaRefine:=", True,
            "DoMaterialLambda:=", True,
            "SetLambdaTarget:=", False,
            "Target:=", 0.3333,
            "UseMaxTetIncrease:=", False,
            "PortAccuracy:=", 2,
            "UseABCOnPort:=", False,
            "SetPortMinMaxTri:=", False,
            "UseDomains:=", False,
            "UseIterativeSolver:=", False,
            "SaveRadFieldsOnly:=", False,
            "SaveAnyFields:=", True,
            "IESolverType:=", "Auto",
            "LambdaTargetForIESolver:=", 0.15,
            "UseDefaultLambdaTgtForIESolver:=", True,
        ],
    )
    oAnalysis.InsertFrequencySweep(
        "Setup1",
        [
            "NAME:Sweep",
            "IsEnabled:=", True,
            "RangeType:=", "LinearStep",
            "RangeStart:=", "8GHz",
            "RangeEnd:=", "12GHz",
            "RangeStep:=", "0.05GHz",
            "Type:=", "Fast",
            "SaveFields:=", True,
            "SaveRadFields:=", False,
            "ExtrapToDC:=", False,
        ],
    )

    oDesign.AnalyzeAll()
    print("AnalyzeAll completed!", flush=True)

    oReport = oDesign.GetModule("ReportSetup")
    oReport.CreateReport(
        "S Parameter Plot 1",
        "Modal Solution Data",
        "Rectangular Plot",
        "Setup1 : Sweep",
        ["Domain:=", "Sweep"],
        ["Freq:=", ["All"]],
        ["X Component:=", "Freq", "Y Component:=", ["dB(S(1,1))", "dB(S(2,2))", "dB(S(2,1))", "dB(S(3,1))", "dB(S(3,3))"]],
    )
    oReport.CreateReport(
        "Phase Split Plot",
        "Modal Solution Data",
        "Rectangular Plot",
        "Setup1 : Sweep",
        ["Domain:=", "Sweep"],
        ["Freq:=", ["All"]],
        ["X Component:=", "Freq", "Y Component:=", ["ang_deg(S(1,3))", "ang_deg(S(2,3))"]],
    )
    oReport.ExportToFile("S Parameter Plot 1", r"C:\Users\deepa\.gemini\antigravity\brain\7fc2812f-638e-41b9-84c0-4de790d4e297\scratch\wr90_s_params.csv", False)
    oReport.ExportImageToFile("S Parameter Plot 1", os.path.join(IMG_DIR, "e_plane_tee_s_params.png"), 1200, 800)
    oReport.ExportImageToFile("Phase Split Plot", os.path.join(IMG_DIR, "e_plane_tee_phase_split.png"), 1200, 800)

    # Excite Port 3 (1W) for symmetric 10 GHz E-field split
    oSolutions = oDesign.GetModule("Solutions")
    oSolutions.EditSources(
        [
            ["IncludePortPostProcessing:=", False, "SpecifySystemPower:=", False],
            ["Name:=", "1:1", "Magnitude:=", "0W", "Phase:=", "0deg"],
            ["Name:=", "2:1", "Magnitude:=", "0W", "Phase:=", "0deg"],
            ["Name:=", "3:1", "Magnitude:=", "1W", "Phase:=", "0deg"],
        ]
    )

    oFields = oDesign.GetModule("FieldsReporter")
    oFields.CreateFieldPlot([
        "NAME:Mag_E1",
        "SolutionName:=", "Setup1 : LastAdaptive",
        "UserSpecifyName:=", 0,
        "UserSpecifyFolder:=", 0,
        "QuantityName:=", "Mag_E",
        "PlotFolder:=", "E Field",
        "StreamlinePlot:=", False,
        "AdjacentSidePlot:=", False,
        "FullModelPlot:=", False,
        "IntrinsicVar:=", "Freq='10GHz' Phase='0deg'",
        "PlotGeomInfo:=", [1, "Volume", "ObjList", 1, "MainArm"],
        "FilterBoxes:=", [0],
        [
            "NAME:PlotOnVolumeSettings",
            "PlotIsoSurface:=", True,
            "PointSize:=", 1,
            "Refinement:=", 0,
            "CloudSpacing:=", 0.5,
            "CloudMinSpacing:=", -1,
            "CloudMaxSpacing:=", -1,
            "ShadingType:=", 0,
            "IsoMapTransparency:=", True,
            "IsoTransparency:=", 0.8,
            "IsoTransScaleThreshold:=", 0.2,
            ["NAME:Arrow3DSpacingSettings", "ArrowUniform:=", True, "ArrowSpacing:=", 0, "MinArrowSpacing:=", 0, "MaxArrowSpacing:=", 0],
        ],
        "EnableGaussianSmoothing:=", False,
        "SurfaceOnly:=", False,
    ])

    oEditor.FitAll()
    oEditor.ExportModelImageToFile(
        os.path.join(IMG_DIR, "e_plane_tee_10ghz.png"), 1200, 900,
        ["NAME:SaveImageParams", "ShowAxis:=", "True", "ShowGrid:=", "False", "ShowRuler:=", "True", "ShowRegion:=", "Default", "Selections:=", "", "FieldPlotSelections:=", "Mag_E1"]
    )
    oProject.SaveAs(PROJECT_PATH, True)
    print("Saved WR-90 E-Plane Tee project and images!", flush=True)

    ScriptEnv.Shutdown()
    os._exit(0)

if __name__ == "__main__":
    main()
