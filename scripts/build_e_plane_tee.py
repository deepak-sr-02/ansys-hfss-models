import os
import sys

sys.path.append(r"C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM\PythonFiles\DesktopPlugin")
import ScriptEnv

PROJECT_SAVE_PATH = r"C:\Users\deepa\Desktop\E_Plane_Tee_XBand_10GHz.aedt"

def main():
    ScriptEnv.Connect(50051)
    oProject = oDesktop.NewProject()
    oDesign = oProject.InsertDesign("HFSS", "HFSSDesign1", "DrivenModal", "")

    oDesign.SetSolutionType("DrivenModal", False)
    oEditor = oDesign.SetActiveEditor("3D Modeler")
    existing_objs = list(oEditor.GetObjectsInGroup("All"))
    if existing_objs:
        oEditor.Delete(["NAME:Selections", "Selections:=", ",".join(existing_objs)])

    oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

    # Video waveguide dimensions: a = 15 mm, b = 7.5 mm
    # 1. Main collinear arm along Y: [-7.5, -20, -3.75], XSize=15, YSize=40, ZSize=7.5
    oEditor.CreateBox(
        [
            "NAME:BoxParameters",
            "XPosition:=", "-7.5mm",
            "YPosition:=", "-20mm",
            "ZPosition:=", "-3.75mm",
            "XSize:=", "15mm",
            "YSize:=", "40mm",
            "ZSize:=", "7.5mm",
        ],
        [
            "NAME:Attributes",
            "Name:=", "Box1",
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

    # 2. E-plane branch arm along +Z: [-7.5, -3.75, 0], XSize=15, YSize=7.5, ZSize=20
    oEditor.CreateBox(
        [
            "NAME:BoxParameters",
            "XPosition:=", "-7.5mm",
            "YPosition:=", "-3.75mm",
            "ZPosition:=", "0mm",
            "XSize:=", "15mm",
            "YSize:=", "7.5mm",
            "ZSize:=", "20mm",
        ],
        [
            "NAME:Attributes",
            "Name:=", "Box2",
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

    # 3. Unite Box1 and Box2 into E_Plane_Tee
    oEditor.Unite(
        ["NAME:Selections", "Selections:=", "Box1,Box2"],
        ["NAME:UniteParameters", "KeepOriginals:=", False],
    )
    print("Created united E-Plane Tee (15 x 7.5 mm)", flush=True)

    # 4. Assign 3 Wave Ports with Integration Lines
    f_port1 = oEditor.GetFaceByPosition([
        "NAME:FaceParameters", "BodyName:=", "Box1",
        "XPosition:=", "0mm", "YPosition:=", "-20mm", "ZPosition:=", "0mm"
    ])
    f_port2 = oEditor.GetFaceByPosition([
        "NAME:FaceParameters", "BodyName:=", "Box1",
        "XPosition:=", "0mm", "YPosition:=", "20mm", "ZPosition:=", "0mm"
    ])
    f_port3 = oEditor.GetFaceByPosition([
        "NAME:FaceParameters", "BodyName:=", "Box1",
        "XPosition:=", "0mm", "YPosition:=", "0mm", "ZPosition:=", "20mm"
    ])
    print("Port faces:", f_port1, f_port2, f_port3, flush=True)

    oBoundary = oDesign.GetModule("BoundarySetup")
    for bname in list(oBoundary.GetBoundaries()):
        pass
    oBoundary.DeleteAllBoundaries()

    oBoundary.AssignWavePort([
        "NAME:1",
        "Faces:=", [int(f_port1)],
        "NumModes:=", 1,
        "UseLineModeAlignment:=", False,
        "DoDeembed:=", False,
        "RenormalizeAllTerminals:=", True,
        [
            "NAME:Modes",
            [
                "NAME:Mode1",
                "ModeNum:=", 1,
                "UseIntLine:=", True,
                ["NAME:IntLine", "Start:=", ["0mm", "-20mm", "-3.75mm"], "End:=", ["0mm", "-20mm", "3.75mm"]],
                "AlignmentGroup:=", 0,
                "CharImp:=", "Zpi",
            ],
        ],
        "ShowReporterFilter:=", False,
        "ReporterFilter:=", [True],
        "UseAnalyticAlignment:=", False,
    ])
    oBoundary.AssignWavePort([
        "NAME:2",
        "Faces:=", [int(f_port2)],
        "NumModes:=", 1,
        "UseLineModeAlignment:=", False,
        "DoDeembed:=", False,
        "RenormalizeAllTerminals:=", True,
        [
            "NAME:Modes",
            [
                "NAME:Mode1",
                "ModeNum:=", 1,
                "UseIntLine:=", True,
                ["NAME:IntLine", "Start:=", ["0mm", "20mm", "-3.75mm"], "End:=", ["0mm", "20mm", "3.75mm"]],
                "AlignmentGroup:=", 0,
                "CharImp:=", "Zpi",
            ],
        ],
        "ShowReporterFilter:=", False,
        "ReporterFilter:=", [True],
        "UseAnalyticAlignment:=", False,
    ])
    oBoundary.AssignWavePort([
        "NAME:3",
        "Faces:=", [int(f_port3)],
        "NumModes:=", 1,
        "UseLineModeAlignment:=", False,
        "DoDeembed:=", False,
        "RenormalizeAllTerminals:=", True,
        [
            "NAME:Modes",
            [
                "NAME:Mode1",
                "ModeNum:=", 1,
                "UseIntLine:=", True,
                ["NAME:IntLine", "Start:=", ["0mm", "-3.75mm", "20mm"], "End:=", ["0mm", "3.75mm", "20mm"]],
                "AlignmentGroup:=", 0,
                "CharImp:=", "Zpi",
            ],
        ],
        "ShowReporterFilter:=", False,
        "ReporterFilter:=", [True],
        "UseAnalyticAlignment:=", False,
    ])
    print("Assigned Wave Ports 1, 2, 3", flush=True)

    # 5. Analysis Setup1 at 10 GHz + Fast Sweep 8-12 GHz
    oAnalysis = oDesign.GetModule("AnalysisSetup")
    for sname in list(oAnalysis.GetSetups()):
        oAnalysis.DeleteSetups([sname])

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
    print("Inserted Setup1 (10 GHz) and Fast Sweep (8-12 GHz)", flush=True)

    oEditor.FitAll()
    val = oDesign.ValidateDesign()
    print("ValidateDesign:", val, flush=True)

    print("Running AnalyzeAll...", flush=True)
    oDesign.AnalyzeAll()
    print("AnalyzeAll completed!", flush=True)

    oReport = oDesign.GetModule("ReportSetup")
    for rname in list(oReport.GetAllReportNames()):
        oReport.DeleteReports([rname])

    oReport.CreateReport(
        "S Parameter Plot 1",
        "Modal Solution Data",
        "Rectangular Plot",
        "Setup1 : Sweep",
        ["Domain:=", "Sweep"],
        ["Freq:=", ["All"]],
        ["X Component:=", "Freq", "Y Component:=", ["dB(S(1,1))", "dB(S(2,1))", "dB(S(3,1))", "dB(S(3,3))"]],
    )
    print("Created S Parameter Plot 1", flush=True)

    # 6. Create Mag_E1 field plot at 10 GHz on the E-plane Tee (like 9:26 in video)
    oFields = oDesign.GetModule("FieldsReporter")
    for pname in list(oFields.GetFieldPlotNames()):
        oFields.DeleteFieldPlot([pname])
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
        "PlotGeomInfo:=", [1, "Volume", "ObjList", 1, "Box1"],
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
    print("Created Mag_E1 field plot at 10 GHz", flush=True)

    oProject.SaveAs(PROJECT_SAVE_PATH, True)
    print("Saved solved project to:", PROJECT_SAVE_PATH, flush=True)

    ScriptEnv.Release()
    os._exit(0)

if __name__ == "__main__":
    main()
