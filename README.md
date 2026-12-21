# Toyota Townace CR26 — 3D Printed Trim Cover (All Iterations)

Complete iteration history of the scan-fitted Toyota Townace CR26 lower trim cover project, from the initial single-side prototype (`output/`) through the latest four-cover relief revision (`TOWNACE_REV17_END_RELIEF/`).

Each iteration is stored in its own directory **and** committed chronologically to `main` so you can browse any version directly on GitHub or inspect the history via `git log`.

## Latest Print-Ready Revision

- **`TOWNACE_REV17_END_RELIEF/print/`** — `Left_Bumper_REV17.stl`, `Right_Bumper_REV17.stl`, `Left_Wheel_REV17.stl`, `Right_Wheel_REV17.stl`
- **`TOWNACE_REV17_END_RELIEF/assembly/`** & **`Digital_Fit/`** — FreeCAD assembly and digital fit check files

## Iteration History

| # | Folder | Summary |
|---|---|---|
| 0 | `analysis/` | Scan alignment, section plots, registration data, and aligned STL/NPZ/USDA meshes (raw `capture_*.jpg` frames excluded) |
| 1 | `output/` | Initial scan-fitted lower trim cover CAD prototype (STEP, STL, FreeCAD) |
| 2 | `grained_v2/` | Grained surface prototype (`v2`) |
| 3 | `release_v3/` | Revision 3 — both handed grained prototypes (Cover A & Cover B), drawings, models, tests, and source |
| 4 | `release_v4/` | Revision 4 — native FreeCAD TechDraw A4 engineering drawings |
| 5 | `MODIFIED_ENDER_3_V3_SE/` | Full-size split design with joint and fastener holes for Creality Ender 3 V3 SE |
| 6 | `COVER_B_REV2/` | Cover B revision 2 — updated locating features across both halves |
| 7 | `COVER_B_REV3_LIGHTER/` | Cover B revision 3 — lighter design for both halves |
| 8 | `COVER_B_REV3_LIGHTER 2/` | Cover B revision 3 variant with multi-infill 3MF and bolt-mount modifier STLs |
| 9 | `ORCA_COVER_B_WHEEL_PLA/` | OrcaSlicer PLA setup for Cover B wheel half |
| 10 | `VAN_DIGITAL_FIT_2026_11_14/`, `fit_review_2026_11_14/`, `RIGHT_SIDE_SCAN_REVIEW/` | Right-side digital fit checks and scan review |
| 11 | `COVER_B_BUMPER_REV4_RIGHT/` | Bumper REV4 — right-side body-line return |
| 12 | `COVER_B_BUMPER_REV5_RESHAPED/`, `RIGHT_SIDE_REV5_DIGITAL_ASSEMBLY/` | Bumper REV5 — outer geometry reshaped inward (supersedes REV4) + right-side digital assembly |
| 13 | `COVER_B_BUMPER_REV6_SMOOTH/` | Bumper REV6 — smoothed right bumper curve |
| 14 | `COVER_B_BUMPER_REV7_INWARD/` | Bumper REV7 — centre area pulled inward |
| 15 | `COVER_B_BUMPER_REV8_PURPLE_CURVE/` | Bumper REV8 — curve reshaped toward guide line |
| 16 | `ORCA_BUMPER_REV9_LIGHT_5PCT/` | Bumper REV9 — OrcaSlicer 5% Gyroid / 2-wall black PLA setup |
| 17 | `ORCA_BUMPER_REV10_UNDER50_RECT/` | Bumper REV10 — sub-50 g rectilinear infill OrcaSlicer setup |
| 18 | `ORCA_PREVIOUS_PROJECT_BACKUP/` | Previous OrcaSlicer project backup |
| 19 | `TOWNACE_REV11_FOUR_COVERS/` | REV11 — unified four-cover set (left & right bumper/wheel halves) |
| 20 | `TOWNACE_REV12_BODYLINE/` | REV12 — bodyline update for all four covers |
| 21 | `TOWNACE_REV13_FINISH/` | REV13 — finish update and digital fit check |
| 22 | `TOWNACE_REV14_LOWER_FLOOR/` | REV14 — lowered floor geometry |
| 23 | `TOWNACE_REV15_CONTINUOUS/` | REV15 — continuous curves across covers |
| 24 | `TOWNACE_REV16_FAIR_RIM/` | REV16 — faired top rim curve (fills marked dips) |
| 25 | `TOWNACE_REV17_END_RELIEF/` | REV17 — removes bumper-half end loops, enlarges floor openings with 3 mm fillets, adds 0.5 mm underside chamfers |

## What's Excluded (`.gitignore`)

To keep the repository fast and maintainable on GitHub, the following are excluded locally:
- `.venv/` Python virtual environment
- `*.zip` archive bundles (unzipped contents are tracked directly)
- `*.FCBak` FreeCAD backup files and `*.gcode` sliced toolpaths
- `analysis/capture_*.jpg` raw photogrammetry photos
- `*.log`, `*.done`, `*.error`, `tmp/`, `.DS_Store`, and duplicate folders (`COVER_B_REV3_LIGHTER 3/`, `ORIGINAL/`, root `/print/`)

> **Note:** As noted in the individual iteration READMEs, these are scan-fitted prototype models; physical fit should be verified before final installation.
