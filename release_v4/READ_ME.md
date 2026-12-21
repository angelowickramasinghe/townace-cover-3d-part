# Townace CR26 — native FreeCAD TechDraw, drawing revision 4

Issued 16 October 2026. This replaces the previous presentation drawings; the revision 3 part and printing meshes are unchanged.

Open Townace_CR26_Native_TechDraw.FCStd in FreeCAD, expand Sheet1–Sheet6 and double-click a sheet. The document contains native TechDraw pages, projected CAD views, dimensions, editable notes, title templates and three section views. The source smooth solids and fastener-axis datum lines are included. Fine decorative graining remains in the revision 3 print STLs; it is specified by notes on these drawings rather than drawn as hundreds of thousands of triangles.

The combined PDF contains the six native FreeCAD PDF exports, merged without rasterizing the views. Empty colour-setting operators emitted by Qt have been removed from the PDF where necessary; no geometry or dimension text is replaced.

## Drawing conventions
- FreeCAD ISO 5457 A4 landscape sheet template, zone references and ISO 7200-style title fields.
- First-angle orthographic arrangement and projection symbol.
- Preferred scales: 1:2 cover views, 1:5 isometric cover views, 1:1 sections and 2:1 cap/detail views.
- Dimensions in mm, ISO-oriented dimension style, 3.5 mm dimension lettering, 0.35 mm visible lines and 0.18 mm dimension lines.
- Hatched native sections and cutting-plane references on Side A.
- Parentheses mark the scan-derived 339.4 mm reference fastener spacing.
- The fastener reference dimensions attach to native datum-axis lines using the designed mounting coordinates. If mounting coordinates change, update those datum lines too.

The drawings use these conventions; they are not a claim of independently certified compliance with every clause of a standard. No unverified general manufacturing tolerance or approval is assigned. Freeform geometry is defined by the CAD and construction-coordinate schedule, not by scaling the paper. Print the PDF at Actual Size on A4 landscape.

## Sheet contents
1. Side A arrangement, dimensions and isometric view.
2. Mirrored Side B arrangement, dimensions and isometric view.
3. Shell sections and loft-control station coordinates.
4. Mounting slots, ears and reinforcement information.
5. Access caps and decorative graining specification.
6. Drawing conventions, fabrication starting settings and release limitations.

Feature_Dimensions.csv and design_parameters.json accompany the sheets for the full construction-coordinate schedule.

## Fit status
These remain reconstructed prototypes. The van's physical scale, opposite-side mounting arrangement, hardware stack, print shrinkage and retention have not been verified. Print the grain sample, two mounting tests per side, matching caps and spacing gauge before full-size covers. The existing revision 3 model/print package remains the fabrication source.

## Standards and software references
- ISO 7200 title data: https://www.iso.org/standard/35446.html
- ISO 128-2 line conventions: https://www.iso.org/standard/83355.html
- FreeCAD TechDraw API: https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/TechDraw_API.md
- FreeCAD PDF export: https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/TechDrawGui_API.md
