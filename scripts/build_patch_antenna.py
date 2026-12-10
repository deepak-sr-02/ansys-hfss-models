import os
import sys

sys.path.append(r"C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM\PythonFiles\DesktopPlugin")
import ScriptEnv

PROJECT_SAVE_PATH = r"C:\Users\deepa\Desktop\Microstrip_Patch_Antenna.aedt"

def main():
    ScriptEnv.Connect(50052)
    oProject = oDesktop.GetActiveProject()
    if oProject is None:
        oProject = oDesktop.NewProject()

    # Use existing HFSSDesign1 if present and empty, else create fresh HFSSDesign1
    existing_designs = list(oProject.GetDesigns())
    oDesign = None
    for d in existing_designs:
        if d.GetName() == "HFSSDesign1":
            oDesign = d
            break
    if oDesign is None:
        oDesign = oProject.InsertDesign("HFSS", "HFSSDesign1", "DrivenModal", "")
    else:
        oProject.SetActiveDesign("HFSSDesign1")
        oDesign = oProject.GetActiveDesign()

    oDesign.SetSolutionType("DrivenModal", False)
    oEditor = oDesign.SetActiveEditor("3D Modeler")

    # Clear existing objects if any (in case of rerun)
    existing_objs = list(oEditor.GetObjectsInGroup("All"))
    if existing_objs:
        oEditor.Delete(["NAME:Selections", "Selections:=", ",".join(existing_objs)])

    # Set model units to mm
    oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

    # 1. Ground plane: 60x60 mm at (-30, -30, 0)
    oEditor.CreateRectangle(
        [
            "NAME:RectangleParameters",
            "IsCovered:=", True,
            "XStart:=", "-30mm",
            "YStart:=", "-30mm",
            "ZStart:=", "0mm",
            "Width:=", "60mm",
            "Height:=", "60mm",
            "WhichAxis:=", "Z",
        ],
        [
            "NAME:Attributes",
            "Name:=", "ground",
            "Flags:=", "",
            "Color:=", "(143 175 143)",
            "Transparency:=", 0,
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
    print("Created ground", flush=True)

    # 2. Dielectric substrate: 60x60x1.6 mm FR4_epoxy at (-30, -30, 0)
    oEditor.CreateBox(
        [
            "NAME:BoxParameters",
            "XPosition:=", "-30mm",
            "YPosition:=", "-30mm",
            "ZPosition:=", "0mm",
            "XSize:=", "60mm",
            "YSize:=", "60mm",
            "ZSize:=", "1.6mm",
        ],
        [
            "NAME:Attributes",
            "Name:=", "substrate",
            "Flags:=", "",
            "Color:=", "(143 175 143)",
            "Transparency:=", 0.2,
            "PartCoordinateSystem:=", "Global",
            "UDMId:=", "",
            "MaterialValue:=", "\"FR4_epoxy\"",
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
    print("Created substrate", flush=True)

    # 3. Microstrip patch: 29.4 x 38 mm at (-29.4/2, -38/2, 1.6)
    oEditor.CreateRectangle(
        [
            "NAME:RectangleParameters",
            "IsCovered:=", True,
            "XStart:=", "-14.7mm",
            "YStart:=", "-19mm",
            "ZStart:=", "1.6mm",
            "Width:=", "29.4mm",
            "Height:=", "38mm",
            "WhichAxis:=", "Z",
        ],
        [
            "NAME:Attributes",
            "Name:=", "patch",
            "Flags:=", "",
            "Color:=", "(255 128 0)",
            "Transparency:=", 0,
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
    print("Created patch", flush=True)

    # 4. Feed line: 30 x 3 mm at (0, -1.5, 1.6)
    oEditor.CreateRectangle(
        [
            "NAME:RectangleParameters",
            "IsCovered:=", True,
            "XStart:=", "0mm",
            "YStart:=", "-1.5mm",
            "ZStart:=", "1.6mm",
            "Width:=", "30mm",
            "Height:=", "3mm",
            "WhichAxis:=", "Z",
        ],
        [
            "NAME:Attributes",
            "Name:=", "feed",
            "Flags:=", "",
            "Color:=", "(255 128 0)",
            "Transparency:=", 0,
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
    print("Created feed", flush=True)

    # 5. Inset cut: (-9.5) x 5 mm at (14.7, -2.5, 1.6)
    oEditor.CreateRectangle(
        [
            "NAME:RectangleParameters",
            "IsCovered:=", True,
            "XStart:=", "14.7mm",
            "YStart:=", "-2.5mm",
            "ZStart:=", "1.6mm",
            "Width:=", "-9.5mm",
            "Height:=", "5mm",
            "WhichAxis:=", "Z",
        ],
        [
            "NAME:Attributes",
            "Name:=", "cut",
            "Flags:=", "",
            "Color:=", "(143 175 143)",
            "Transparency:=", 0,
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
    print("Created cut", flush=True)

    # 6. Boolean: Subtract cut from patch, then Unite patch and feed
    oEditor.Subtract(
        ["NAME:Selections", "Blank Parts:=", "patch", "Tool Parts:=", "cut"],
        ["NAME:SubtractParameters", "KeepOriginals:=", False],
    )
    oEditor.Unite(
        ["NAME:Selections", "Selections:=", "patch,feed"],
        ["NAME:UniteParameters", "KeepOriginals:=", False],
    )
    print("Completed Subtract and Unite on patch", flush=True)

    # 7. Lumped port rectangle in YZ plane (WhichAxis = X): (30, -1.5, 1.6), YSize=3mm, ZSize=-1.6mm
    oEditor.CreateRectangle(
        [
            "NAME:RectangleParameters",
            "IsCovered:=", True,
            "XStart:=", "30mm",
            "YStart:=", "-1.5mm",
            "ZStart:=", "1.6mm",
            "Width:=", "3mm",
            "Height:=", "-1.6mm",
            "WhichAxis:=", "X",
        ],
        [
            "NAME:Attributes",
            "Name:=", "port",
            "Flags:=", "",
            "Color:=", "(255 0 255)",
            "Transparency:=", 0,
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
    port_bb = oEditor.GetObjectBoundingBox("port")
    print("Created port, bounding box:", port_bb, flush=True)

    # 8. Radiation air box: (-40, -40, -20), 80 x 80 x 40 mm, air, transparency=1
    oEditor.CreateBox(
        [
            "NAME:BoxParameters",
            "XPosition:=", "-40mm",
            "YPosition:=", "-40mm",
            "ZPosition:=", "-20mm",
            "XSize:=", "80mm",
            "YSize:=", "80mm",
            "ZSize:=", "40mm",
        ],
        [
            "NAME:Attributes",
            "Name:=", "Radiation",
            "Flags:=", "",
            "Color:=", "(143 175 143)",
            "Transparency:=", 1,
            "PartCoordinateSystem:=", "Global",
            "UDMId:=", "",
            "MaterialValue:=", "\"air\"",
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
    print("Created Radiation box", flush=True)

    # 9. Assign boundaries & excitations
    oBoundary = oDesign.GetModule("BoundarySetup")
    oBoundary.AssignPerfectE(
        [
            "NAME:PerfE1",
            "Objects:=", ["ground", "patch"],
            "InfGroundPlane:=", False,
        ]
    )
    print("Assigned PerfE1", flush=True)

    oBoundary.AssignRadiation(
        [
            "NAME:Rad1",
            "Objects:=", ["Radiation"],
            "IsFssReference:=", False,
            "IsForPML:=", False,
        ]
    )
    print("Assigned Rad1", flush=True)

    oBoundary.AssignLumpedPort(
        [
            "NAME:1",
            "Objects:=", ["port"],
            "LumpedPortType:=", "Modal",
            "DoDeembed:=", False,
            "ImpedanceType:=", "Impedance",
            [
                "NAME:Modes",
                [
                    "NAME:Mode1",
                    "ModeNum:=", 1,
                    "UseIntLine:=", True,
                    [
                        "NAME:IntLine",
                        "Start:=", ["30mm", "0mm", "0mm"],
                        "End:=", ["30mm", "0mm", "1.6mm"],
                    ],
                    "AlignmentGroup:=", 0,
                    "CharImp:=", "Zpi",
                    "RenormImp:=", "50ohm",
                ],
            ],
            "ShowReporterFilter:=", False,
            "ReporterFilter:=", [True],
            "Impedance:=", "50ohm",
        ]
    )
    print("Assigned Lumped Port 1", flush=True)

    # 10. Analysis Setup1: 2.4 GHz, Max Passes = 20, Max Delta S = 0.02
    oAnalysis = oDesign.GetModule("AnalysisSetup")
    oAnalysis.InsertSetup(
        "HfssDriven",
        [
            "NAME:Setup1",
            "SolveType:=", "Single",
            "Frequency:=", "2.4GHz",
            "MaxDeltaS:=", 0.02,
            "UseMatrixConv:=", False,
            "MaximumPasses:=", 20,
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
    print("Inserted Setup1", flush=True)

    # Frequency Sweep: Fast, Linear Step 1 GHz to 3 GHz, step 0.02 GHz (101 points) with SaveFields=True
    oAnalysis.InsertFrequencySweep(
        "Setup1",
        [
            "NAME:Sweep",
            "IsEnabled:=", True,
            "RangeType:=", "LinearStep",
            "RangeStart:=", "1GHz",
            "RangeEnd:=", "3GHz",
            "RangeStep:=", "0.02GHz",
            "Type:=", "Fast",
            "SaveFields:=", True,
            "SaveRadFields:=", True,
            "ExtrapToDC:=", False,
        ],
    )
    print("Inserted Fast Sweep", flush=True)

    # 11. Far Field Infinite Sphere Setup: Phi 0..360 step 10, Theta 0..180 step 10
    oRadField = oDesign.GetModule("RadField")
    oRadField.InsertInfiniteSphereSetup(
        [
            "NAME:Infinite Sphere1",
            "UseCustomRadiationSurface:=", False,
            "CSDefinition:=", "Theta-Phi",
            "Polarization:=", "Linear",
            "ThetaStart:=", "0deg",
            "ThetaStop:=", "180deg",
            "ThetaStep:=", "10deg",
            "PhiStart:=", "0deg",
            "PhiStop:=", "360deg",
            "PhiStep:=", "10deg",
            "UseLocalCS:=", False,
        ]
    )
    print("Inserted Infinite Sphere1", flush=True)

    # Fit view and save to Desktop
    oEditor.FitAll()
    oProject.SaveAs(PROJECT_SAVE_PATH, True)
    print("Saved project to:", PROJECT_SAVE_PATH, flush=True)

    # Validate design
    validation = oDesign.ValidateDesign()
    print("ValidateDesign result:", validation, flush=True)

    ScriptEnv.Release()
    os._exit(0)

if __name__ == "__main__":
    main()
