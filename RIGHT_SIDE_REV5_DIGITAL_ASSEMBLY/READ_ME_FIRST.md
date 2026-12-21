# RIGHT-side mounting area with REV5 bumper

Open `Van_RIGHT_Mounting_Area_with_REV5.FCStd` in FreeCAD.

- GREY: the actual original, unmirrored RIGHT-side scan, converted to millimetres. This is a partial open scan mesh, not a newly measured solid body.
- ORANGE: REV5 bumper with the existing outer wall and floor reshaped inward. No extra top return was added.
- BLUE: unchanged wheel-half CAD reference for the part already printed.
- RED lines: nominal mounting-axis references, not independently surveyed measurements.

The visible cover meshes are simplified for smooth viewing. The hidden “Full resolution meshes” group contains the exact assembly meshes. Toggle visibility to inspect those instead; do not display both versions together.

## Digital check result
No bumper intersection was detected in the performed tests: 3,876 scan points and 3,852 scan edges. The revised bumper has no solid overlap with the reference wheel half or joining plates. See the copied Validation.json for the recorded results.

The candidate placement retains the previous X translation of -3.6344 mm; the photos do not establish a measured, fully seated pose. Earlier potential scan interference at the already printed wheel half remains unresolved. These checks cannot establish perfect physical fit, scan accuracy, bolt/washer clearance, print shrinkage or tightening strength. The partial scan cannot certify all unseen vehicle surfaces.

## Print model
The current printable bumper is in the adjacent `COVER_B_BUMPER_REV5_RESHAPED/print/` folder, named `Cover_B_Bumper_REV5_RESHAPED_NO_TOP_ADDITION.stl`. The assembly is a review model, not a slicer project. Print the existing small contour tests and check the seated assembly before committing to the full bumper.
