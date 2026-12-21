# Cover B bumper fit review — 14 November 2026

The supplied COVER_B_REV3_LIGHTER 3/print/Cover_B_Bumper_REV3_PETG.stl is byte-for-byte identical to the revision 3 bumper print STL. All 17 supplied photographs were reviewed. They show the existing cover held against the vehicle, with its seam on the left and an exposed vehicle mounting hole farther left. They do not establish rear-mount seating, actual hole spacing or socket dimensions. No measurement was supplied. The reply "It is alright" is acknowledged, but is not a numerical measurement or confirmation of the underside socket geometry.

## What the model checks establish
- Bumper mesh: watertight, one component.
- Matched against Cover_B_Wheel_REV3: zero half-to-half intersection volume.
- Designed seam gap: 0.30 mm.
- Pins: diameter 3.9 mm; matching sockets: diameter 4.6 mm; nominal radial clearance 0.35 mm.
- Zero digital interference with the existing B front joining plate, floor joining plate and bumper cap.
- Bumper body length: 171.85 mm; overall length including locating pins: 177.95 mm.
- Original source-coordinate mount X=3.6344; wheel seam edge X=158.15. Required longitudinal difference: 154.5156 mm (154.5 rounded).

These checks establish compatibility with the matching digital model, not the actual printed part or van. Fit is not certified or guaranteed. Do not change the model scale to compensate for a mismatch.

## Physical check before the full bumper print
Seat the printed wheel half with the correct rigid spacer/support and loosely fit its bolt. Measure parallel to the cover's longitudinal axis from its flat seam edge to the centre of the exposed vehicle mounting hole. Compare with 154.5 mm. This is the longitudinal component, not a sloping diagonal measurement. Also verify the two underside seam sockets and that the printed width/height were not scaled or distorted. Even a matching length does not establish vertical/depth clearance.

## Optional reduced-material check STL
Bumper_Seam_to_Mount_Check_ONLY.stl retains exact subsets of the bumper's actual mounting region, seam region and locating pins, connected by a narrow strip of its outer wall. No length reduction or scaling was applied. It uses about 57.1% of the full bumper solid volume, before supports or slicer changes. This is a flexible alignment specimen, not an installable road-use part or a structural load test. Support it while checking alignment; do not bend it to make the bolt fit.

Import this check STL at 100% in mm. It is already oriented with the long axis along printer Y and the pins facing Y-. Do not apply the additional -90-degree rotation used for the original print file. Its bounds are approximately 91.75 x 177.95 x 56.34 mm. Print alone with 6 mm brim on the Ender 3 V3 SE.

Black PLA trial starting settings: 0.4 nozzle; 0.16 layers / 0.20 first; 0.42 wall width; 0.35 top width; Arachne; 3 global walls; 8% Gyroid. Set the mount foot/tab and pin bases locally to 5 walls with 100% infill at the mount and 40% at the seam. Select support beneath mounting bridges and pin undersides; inspect the narrow connecting strip for unsupported extrusion and support it as needed. Retain 210 C first / 205 C subsequent nozzle, 60 C bed only if within the actual filament specification. Do not use this specimen as evidence of PLA suitability for exterior automotive heat exposure.

The full bumper STL remains unchanged. A full print can still fail to fit if the seated mounting distance, print scale, shrinkage, support removal, washer/spacer stack or the physical socket fit differs from the CAD assumptions.
