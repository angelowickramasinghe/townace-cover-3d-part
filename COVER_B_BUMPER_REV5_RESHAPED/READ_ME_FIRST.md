# Bumper REV5 — outer geometry reduced inward, NO TOP ADDITION

This supersedes the added-return approach of REV4. The model starts from the revision 3 bumper and reshapes its existing wall, floor and supporting webs inward. It does NOT contain the REV4 top lip or any added roof/return.

## What changed
- Outer wall moved inward by up to 23.65 mm, following the original RIGHT-side scan's body profile in the main region.
- Floor and web depth shortened through a continuous monotone Z deformation; reinforced rear mounting-bearing surfaces stay in their original positions.
- Existing floor cut-outs and exterior graining retained through the deformation.
- Existing access-hole XY diameter retained; its contoured cap is reshaped to suit the new face. Use the included REV5 bumper cap rather than assuming the older contoured cap will seat correctly.
- The seam, joining plate interfaces and locating pins are preserved. No deformation occurs for scan-frame X>=133.5 mm. The unchanged wheel-half geometry is included in the FreeCAD reference view only.

## Necessary seam transition
The already printed wheel half has its existing outward depth. A bumper that follows the body closely everywhere cannot also meet that fixed outer edge without a transition. REV5 blends back to the printed seam across X=80..133.5 mm. The reduced-protrusion profile is therefore strongest over the main bumper region and deliberately returns to the old seam depth near the joint. The gap is not claimed to be uniformly closed all the way into the unchanged wheel half. The transition was widened to avoid a sharp wall kink. See views/Reshaped_Profile_Comparison.png.

## Which files to use
- print/Cover_B_Bumper_REV5_RESHAPED_NO_TOP_ADDITION.stl: full bumper in bed coordinates.
- print/TEST_Reshaped_Contour_X30.stl and X70: small upper-wall contour samples. Check these at the labelled scan-frame positions before a full bumper print. They are section samples, not complete mounting or structural tests.
- print/Cap_B_Bumper_REV5_TPU95A.stl: revised matching flexible cap. Rigid PLA does not reproduce the intended flexing cap behavior.
- Cover_B_Bumper_REV5_RESHAPED_Fit.FCStd: new bumper, old bumper hidden, unreflected RIGHT scan and unchanged wheel reference. This is a mesh-based FreeCAD review document, not a fully parametric PartDesign body.
- assembly/ contains full-resolution, unrotated scan-coordinate meshes for review, not pre-positioned print jobs.

## Material and printing
The new bumper volume is approximately 56,484 mm3 versus 64,594 mm3 for revision 3: 12.56% less solid-model volume. Actual slicer filament use and support use may differ. There is no extra top material.

The full print STL is already oriented with the long axis along printer Y and the locating pins toward Y-. Import in mm at 100%, one half per build. Do not apply another -90-degree rotation. Its footprint remains inside the Ender 3 V3 SE's 220 x 220 x 250 mm volume with a 6 mm brim. STL geometry is material-independent; the included cap is explicitly labelled for TPU95A because it needs flexibility.

For Black PLA trial prints use the previously discussed calibrated 0.4 nozzle profile: 0.16 mm layers, 0.20 first, 0.42 mm wall widths, 0.35 top width, Arachne, 3 walls and 8% Gyroid globally. Use local 5-wall/100% reinforcement at the mounting tab and 5-wall/40% at the seam. The mount-bearing surfaces and seam are fixed; other modifier positions must be checked against the reshaped geometry in the slicer. The old Orca project does not automatically contain REV5.

Supports must be generated and inspected afresh under the shortened mounting bridges, pins and lower returns. The REV4 support instructions for its added upper lip do not apply, because that lip is absent. Review the varying wall geometry and ensure the new wall-to-floor transition is continuous in every sliced layer. No G-code has been generated for REV5. PLA's heat limits still matter for exterior vehicle use.

## Geometry and fit checks
The full print mesh is one watertight component, consistently wound, with no zero-area triangles. The deformation preserves positive depth ahead of the 8 mm rear tab and leaves all material at Z<=24.5 mm fixed before the 0.015 mm export simplification. The 3 mm source wall's projected thickness is retained in the outer region; its normal thickness varies with the new wall slope, especially in the seam transition.

There were no detected intersections in checks of 3,876 scan vertices/centroids and 3,852 scan edges against the bumper. The bumper has zero digital overlap with the reference wheel half and B joining plates; the revised cap overlap is recorded in Validation.json. The native visual model uses a separate 0.15 mm display simplification. Full-resolution print STL governs the manufactured geometry.

The scan is the unmirrored RIGHT-side survey. The prior B candidate alignment (X translation -3.6344 mm) is retained because no new seated-pose measurement was supplied. Therefore this revision corrects the demonstrated outward geometry relative to that candidate pose; it does not establish the actual printed wheel half's seating. Its earlier possible body interference remains unresolved. No part of the already printed wheel half has been changed. Physical fit, washer/spacer stack, print shrinkage and load/heat resistance remain unverified.
