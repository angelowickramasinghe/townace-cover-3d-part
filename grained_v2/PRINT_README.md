# Townace CR26 — grained prototype, revision 2

**Status: suitable for a trial print; NOT approved as a verified vehicle-fitting final part.**

The exterior cosmetic face now has real, raised pebble grain: approximately 1.5 mm feature spacing and up to 0.25 mm outward relief, fading at the edges and access openings. It is a newly designed texture, not a measured Toyota factory grain. Attachment ears, contact surfaces and hole dimensions were not displaced by the graining operation.

## Which file to print

Use `Townace_CR26_Grained_PROTOTYPE.stl`, in **millimetres at 100% scale**, for the full grained prototype. The older STEP file describes the smooth CAD construction and does not include grain. Do not substitute it for the grained STL. Do not add a second slicer fuzzy-skin texture to the STL.

The FreeCAD file contains both the editable smooth construction and a separate grained print mesh. The mesh is visible; the underlying construction is hidden. Grain is mesh geometry, not a parametric STEP surface.

## Print these first

1. `Grain_Sample_40x25mm.stl` to approve the texture and verify whether the chosen nozzle/layer height resolve it.
2. `Fit_Test_Wheel_End.stl` and `Fit_Test_Bumper_End.stl` to check the cover's existing mounting ear positions and clearances. These are the original smooth fit coupons: grain does not change their fitting surfaces.

Check the approximately **339.4 mm** fastener-centre spacing physically on the van before printing the full 371 mm long part. The baseline was estimated from scan texture and is not calibrated metrology. Both coupons fitting individually do not prove their spacing across the whole cover.

## Results of the digital recheck

- Underlying CAD: one valid solid.
- Broad front wall: 100 sampled through-wall rays measured approximately 3.0 mm before outward grain. This is a sampled check, not a global minimum-wall certification.
- Scan interference: zero original scan vertices inside the cover in the earlier check; zero of 6,345 relevant scan-triangle centroids inside in the expanded check. The scan is incomplete and open, so these samples do not prove all-surface or dynamic vehicle clearance.
- Grained STL is reloaded and checked for closed topology, consistent winding, a single connected component, zero degenerate faces and nonzero volume. See the accompanying JSON reports for exact results.

## Unresolved fitting and printing issues

- Screw diameter/thread, usable thread engagement, screw length, and stand-off/spacer thickness have not been established. The rear faces of the mounting ears are offset outward from scanned screw heads; an interference-free model does not prove that these ears will clamp to the van correctly.
- The earlier access-cap design has **0.3 mm radial clearance and no positive latch**. The previous “friction-cap” description was too strong. Those caps are hidden in the new FreeCAD document and are not included as installation-ready print parts. Their retention must be redesigned or positively secured and tested before vehicle use.
- The original plastic clip geometry, scan calibration, tyre/body movement clearance and road-use retention have not been verified.
- Printer, build volume, nozzle, material, orientation/supports and shrinkage compensation are unknown. The cover is about **371 × 58.4 × 91.8 mm** in its current CAD axes; check slicer placement against the actual machine. No G-code or printer-specific profile has been created.

For an outdoor automotive trim prototype, discuss black ASA with the printing service. Prusa identifies ASA as suitable for outdoor use because of UV and temperature resistance and recommends an enclosure for printing. Material choice alone does not validate the mounting design or compensate scan errors. Follow the specific printer/filament manufacturer's settings: https://help.prusa3d.com/article/asa_1809

Do not treat a successful slice or a watertight mesh as proof that this part fits the vehicle perfectly. Hold the full final print until the test pieces, fastener spacing and hardware are confirmed.
