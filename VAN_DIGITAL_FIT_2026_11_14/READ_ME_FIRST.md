# Van mounting area + Cover B: digital fit assembly

Prepared 14 November 2026 from the original metric Van.usdz scan, the saved scan registration and the revision 3 lighter Cover B models. The 17 new photos are visual references. No measured photo-to-scan alignment, camera calibration or photogrammetric reconstruction was performed.

## Open in FreeCAD
Open Townace_Cover_B_Digital_Fit.FCStd. It includes:
- Grey: cropped vehicle mounting surface, derived by reflecting the original scan into the Cover B coordinate frame.
- Blue: nominal revision 3 wheel-half reference (not a scan of the printed plastic).
- Orange: the proposed revision 3 bumper half.
- Yellow/gold: existing B joining plates.
- Red: scan-estimated fastener axes and design seating datums.
- Green: seam reference.
- Hidden original A scan: the actual measured surface in its registered coordinate system.
- Hidden section curves for viewing the source surface and cover at the end mounts and seam.

The cover meshes displayed in the FreeCAD file are simplified for responsiveness, with a simplification tolerance of 0.25 mm. Use the full original assembly STLs in models/ for exact geometry. Full-resolution meshes are used for the fit analysis. Display section curves inherit the display tolerance. Decorative grain is suppressed by the display simplification; the full-resolution STLs retain it.

The B scan is explicitly an ESTIMATE: the original scan was reflected using xB=343-xA, yB=yA, zB=zA, as used in the original mirrored cover design. This does not independently prove that the opposite side of the vehicle is symmetric. We have not stretched, shrunk or moved the bumper to make it appear to fit. The model is not a newly measured complete vehicle body solid.

## What the new photos establish
They show the printed half held under the lower exterior trim, with an exposed vehicle fastener hole across the missing section. They provide a useful appearance and placement reference. They do not expose the complete rear seating interface, socket geometry, fastener engagement or a calibrated length. Hand-held placement is not a confirmed bolted/seated pose. Therefore the photos were not used to overwrite scan dimensions.

## Reading the checks
Fit_Analysis.json records point-containment checks and scan-edge/cover-surface intersection checks against the full-resolution cover meshes. It also records sampled distances to the surveyed surface. The scan is open and incomplete. It has not been capped to invent hidden bodywork or converted into an assumed watertight vehicle solid. Distances apply only to the sampled surveyed surface; they do not establish clearance to all vehicle components, tyres, fasteners or moving parts. Coplanar contacts, scan noise and mesh inaccuracies need separate interpretation.

The original mount axes were visually estimated from the scan. Pitch is 339.3656 mm. The expected longitudinal distance from the seated wheel-half seam edge to the other vehicle mount axis is 154.5156 mm. These remain assumptions until checked on the actual vehicle. Printer shrinkage, first-layer spreading, support remnants, bolt/washer/spacer stack, joint loads and thermal behavior are not validated by digital assembly.

## Sources
- Original survey: /Users/angelowickramasinghe/Downloads/Van.objcap/models/Van.usdz
- Registration: analysis/registration.json, reproduced under source/.
- Full-resolution covers: COVER_B_REV3_LIGHTER/assembly/.
- New photos: /Users/angelowickramasinghe/Downloads/Photos of Cover B in the VAN./

The print files are unchanged. Use this assembly to review the fit; do not treat it as a guarantee of perfect physical fit or an instruction to print before unresolved measurements are checked.

## Result of this run

No intersections were detected in the performed tests. Wheel half: 4,792 scan points and 4,901 scan edges checked. Bumper half: 4,224 scan points and 4,388 scan edges checked. The smallest distances among the representative distance samples were 2.13 mm (wheel) and 1.82 mm (bumper); these are NOT global minimum clearances. The checks do not establish independent B-side symmetry, hidden body geometry, print tolerances or actual spacer/bolt clearance.
