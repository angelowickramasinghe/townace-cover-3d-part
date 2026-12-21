# RIGHT-side scan review — correction, 14 November 2026

The user confirms the original Van.usdz scan is of the RIGHT side of the van.

The original cover was constructed in this scan's coordinate frame and called Side A. Side B was then made by reflecting X. These file letters are construction labels, not independently established left/right identifications.

Therefore:
- The original surveyed surface is the right-side reference. It is not mirrored in this review.
- Source Side A is the cover geometry originally fitted to that right-side scan.
- Cover B is a reflected design. The previous digital scene reflected both the scan and the cover. That demonstrates consistency within a reflected scene; it does not independently establish that the physical printed B is correctly handed for the right side.

The B files in this review retain their actual shape. A translation of -3.6344 mm along X aligns their nominal two fastener X axes to the survey axes (0 and 339.3656 mm), without reflection, scaling, rotation, or modifying the printable parts. This is a CANDIDATE alignment, not a confirmed physical pose. The B end roles and rear tab offsets differ from the originally constructed A geometry. A proper physical registration or mounting measurements are required before changing the unprinted half to match.

No print file has been modified. Right_Side_Check.json records scan-vertex and centroid containment tests for this candidate. It does not contain a new complete triangle-collision test or complete clearance certificate. Display meshes have <=0.25 mm simplification tolerance; tests use the full cover meshes.

The native FreeCAD view uses the unreflected right-side survey. Orange and blue B covers are candidate geometry, with unconfirmed physical alignment. Red markers, if present, show sampled scan points falling inside the candidate part. Their purpose is to identify possible mismatches, not automatically prescribe cutting material away.
