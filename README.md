# APDS Seismic Processing

![Project banner](assets/banner.svg)

APDS seismic processing practice on synthetic SEGY and rps/xps geometry data.

**Project status:** PARTIAL

## How to run

```bash
# from this repository root
jupyter notebook
```

## Special dependencies

Use `requirements.txt` in the repository root.

## Data

| File | Status |
|---|---|
| `line1_geom_1stlive chn.rps` | PRESENT |
| `line1_xyz.xps` | PRESENT |
| `line1_geom_1stlive chn.rps` | PRESENT |
| `line1_xyz.xps` | PRESENT |
| `line1_geom_1stlive chn.rps` | PRESENT |
| `line1_xyz.xps` | PRESENT |
| `line1.sgy` | PRESENT |
| `line1_geom_1stlive chn.rps` | PRESENT |
| `line1_xyz.xps` | PRESENT |
| `cmp_distribution.png` | PRESENT |
| `cmp_point_distribution.png` | PRESENT |
| `fold_distribution_3d.png` | PRESENT |
| `fold_distribution_3d_surface.png` | PRESENT |
| `survey_layout.png` | PRESENT |
| `survey_layout_revised.png` | PRESENT |
| `survey_with_bins.png` | PRESENT |
| `survey_with_bins_revised.png` | PRESENT |
| `dataset_grav.xlsx` | PRESENT |
| `1_curve_analysis.png` | PRESENT |

See `DATA_MANIFEST.md` for original paths and next actions.

## Notebooks

| Notebook | Status | Notes |
|---|---|---|
| `orthogonal_3d_survey_design.ipynb` | RUNNABLE |  |
| `orthogonal_survey_fold_analysis.ipynb` | RUNNABLE |  |
| `prestack_seismic_processing.ipynb` | RUNNABLE |  |
| `prestack_seismic_reader.ipynb` | RUNNABLE |  |
| `segy_line1_header_processing.ipynb` | RUNNABLE |  |
| `segy_line1_metadata_processing.ipynb` | RUNNABLE |  |
| `seismic_60_fold_geometry.ipynb` | RUNNABLE |  |
| `seismic_fold_distribution_animation.ipynb` | RUNNABLE |  |
| `seismic_stacking_chart.ipynb` | RUNNABLE |  |
| `synthetic_seismogram_duplicate.ipynb` | RUNNABLE |  |
| `segy_prestack_processing_line1.ipynb` | EXCLUDE FROM PUSH | Needs: `SP_Line_1`, `line1_geom_1stlive chn.rps`, `line1_xyz.xps` |

## Generated figures

![SYNTHETIC SEGY line1 for APDS prestack notebooks.](assets/figures/synthetic_apds_line1.png)

*SYNTHETIC SEGY line1 for APDS prestack notebooks. Source: `synthetic demo data (tools/make_synthetic_data.py)`.*


## Notes

- Notebook outputs were cleared to keep the repository small; rerun a notebook to regenerate plots.

- **SYNTHETIC demo data:** some datasets here are generated synthetically (fixed seed 2026) 
  for teaching and reproducibility; they are not real field measurements.
