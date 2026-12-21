# Toyota Townace CR26 lower trim cover — scan-fitted prototype

This is a complete replacement-cover CAD prototype for the side captured in `Van.usdz`. It is not an OEM reproduction or a verified exact fit on the physical vehicle. The circled photo is a styling reference and shows the opposite orientation. The geometry has not been mirrored away from the supplied scan.

## Files

- **Townace_CR26_Cover.FCStd** — editable FreeCAD document with cross-section sketches, loft, mounting ears, reinforcement, cuts, separate access caps, and the aligned source scan.
- **Townace_CR26_Cover.step / .stl** — main cover only, in millimetres.
- **Access_Cap_1.stl / Access_Cap_2.stl** — separate cosmetic access plugs. Retention is a trial fit, not verified.
- **Fit_Test_Wheel_End.stl / Fit_Test_Bumper_End.stl** — small sections of the actual cover and mounting ears for initial fit checks.
- **design_parameters.json / build_cover.py** — source parameters and rebuilding script, using FreeCAD's Python modules. Changing JSON alone does not update the saved CAD document; rerun the builder. Individual native sketches and Part features can also be edited in FreeCAD.
- **validation.json** — CAD validity and sampled scan-interference results.
- **Open_Cover.FCMacro** — opens the model with the intended visibility and black appearance in FreeCAD.

## Measurement provenance

Both USDZ files declare `metersPerUnit = 1`. Coordinates were converted to millimetres without an additional scale factor. The main Van scan is more complete than Untitled Object 6 and was used for fitting. Its full bounding box is approximately 726 × 135 × 139 mm, including neighbouring van surfaces and part of the tyre; this is NOT the size of the cover.

The two visible end-fastener centres were estimated from the textured main scan at approximately (-166,18,20) and (168,60,-23) mm in its original axes. Their estimated separation is **339.4 mm**. Submillimetre digits in the CAD coordinates are computational precision, not measurement accuracy. The mounting coordinate system has X along this baseline, Y upward and Z outward. The complete transformation is stored in `../analysis/registration.json`.

Two intermediate open notches are visible near local X=154 and 285.5 mm. They are included as reference datums. No reliable original plastic-clip geometry was present, so OEM snap clips have NOT been invented. The mounting proposal uses the two end fastener locations instead.

## Designed dimensions and assumptions

- Overall longitudinal span: **371 mm** (local X=-14 to +357).
- Nominal shell wall: **3 mm**, with a shaped front, underside return, relief at both ends, and internal reinforcement.
- Rear mounting slots: **7 × 12 mm**, aligned longitudinally; these are chosen design dimensions, not measured screw diameters.
- Front tool-access openings: **18 mm** diameter, with separate 22 mm diameter cover caps.
- Rear faces of the mounting ears: local Z=12 mm at the wheel end and Z=16 mm at the bumper end. These stand away from the scanned screw heads to avoid intersecting the supplied surface. Actual spacer thickness, screw length, thread engagement, washer size, and whether these fasteners may also retain the new cover must be checked on the vehicle before installation. They are not specified from the scan.
- Exterior profile, wall thickness, reinforcements, drainage openings and plug fits are engineered prototype choices. The photograph does not determine the missing cover's exact depth or underside.

## Fit sequence

1. Print both end test sections at **100% / millimetres**, without automatic scaling. Their flat section ends are temporary cuts, not features of the final cover.
2. Hold them against the mounting area and check the upper edge, wheel-side clearance, bumper-side clearance and screw-axis alignment. Check the approximately 339.4 mm end-fastener spacing directly on the vehicle. Do not force the part into place.
3. Resolve mounting hardware and stand-off gaps before producing the full cover. Do not drill the vehicle to accommodate an unverified prototype. Record any required positional adjustments in millimetres.
4. Make the full cover only after these checks. Clearance through steering/suspension travel, retention, material suitability and long-term outdoor durability have not been physically tested. This is cosmetic trim, not a load-bearing step.

## Validation limits

The cover must pass a valid-single-solid check and its exported STL must be watertight. The scan is an open photogrammetry mesh with filled/rough regions, not a dimensionally calibrated watertight vehicle body. Testing whether sampled scan vertices lie inside the cover is a useful interference screen, not proof of all-surface clearance, original clip compatibility or exact vehicle fit. No physical calibration measurement was supplied.
