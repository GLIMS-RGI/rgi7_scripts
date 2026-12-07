# OGGM runs: DEMs, hypsometry and centerlines

The topographic attributes, the hypsometry and the centerlines of RGI 7.0 were
computed with [OGGM](https://oggm.org) on the cluster of the University of Bremen,
outside of the notebooks. These scripts were not in this repository until December
2026: they were copied from the folders where they ran (`~fmaussion/runs/rgi7_rgitopo/`,
`rgi7_data/l5_rgitopo/rgi7_tables/` and `rgi7_data/l6_centerlines/`). Their content is
unchanged, except for the e-mail address in the slurm headers (replaced by `<email>`).

Each `run_slurm_*.sh` file is a slurm array job with one task per RGI region (1 to 19).
It runs the Python script in a Singularity container (`oggm_20230310.sif`) after
installing OGGM at a fixed commit. The scripts download their inputs from
`https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/` and contain paths
specific to that cluster.

## Steps

| Folder | Script (slurm file) | What it does | Output | Used by |
| --- | --- | --- | --- | --- |
| `rgitopo/` | `run_rgi_reg_vardx.py` (`run_slurm_vardx.sh`) | Prepares one folder per glacier with all available DEMs (`dem_source='ALL'`), grid spacing depending on glacier size (`dmax=100`). Input: beta0 outlines (`l4_rgi7b0_tar`) | `RGI70_vardx/` (per-glacier DEM folders, not in this repository) | `hypsometry/`, `centerlines/` |
| `rgitopo/` | `run_rgi_reg_dx.py` (`run_slurm_50.sh`, `run_slurm_100.sh`) | Same with a fixed grid spacing of 50 m or 100 m (tests) | `RGI70_50m/`, `RGI70_100m/` | tests only |
| `hypsometry/` | `stats_rgi_reg_vardx.py` (`run_slurm_vardx.sh`) | DEM quality statistics per glacier and DEM source | `l5_rgitopo/rgi7_tables/output_vardx/dem_statistics_rgi*.csv` | DEM choice |
| `hypsometry/` | `hypso_rgi_reg_vardx.py` (`run_slurm_hypso_vardx.sh`) | Hypsometry and topographic attributes for each DEM source | `l5_rgitopo/rgi7_tables/output_vardx/hypsometry_rgi*_<DEM>.csv` | `postprocessing/beta0_to_beta1`, which picks one DEM per glacier (COPDEM30 where valid, then COPDEM90, then other sources) and records it in the `dem_source` attribute |
| `hypsometry/` | `stats_rgi_reg_dx.py` (`run_slurm_50.sh`) | DEM statistics on the fixed 50 m grids (test) | `output_50m/` | tests only |
| `hypsometry/` | `check.ipynb` | Checks of the hypsometry outputs against the outlines | | |
| `centerlines/` | `run_rgi_reg_vardx.py` (`run_slurm_vardx.sh`) | Glacier masks and centerlines, each glacier with the DEM recorded in its `dem_source` attribute (`dem_source='RGI'`). Input: beta1 outlines (`l5_rgi7b1_zip`) | `l6_centerlines/output/centerlines_rgi*.tar.gz` | `postprocessing/beta1_to_beta2` (centerline product, terminus points) |
| `centerlines/` | `check.ipynb` | Checks of the centerline outputs | | |

## OGGM versions

All commits are available in the [OGGM repository](https://github.com/OGGM/oggm).

| Run | OGGM commit | Date of the slurm file |
| --- | --- | --- |
| DEM preparation (`rgitopo/`) | `7501b4e1690a0b99606d0fb21b521250deda8868` | 2023-06-02 |
| DEM statistics (`hypsometry/stats_*`) | `23b648ea393ec2ba1e2e72742645b85ffe8a1b44` | 2023-06-03 |
| Hypsometry (`hypsometry/hypso_*`) | `c6b05130c3798b4a481fa5c0b46eb2fda97c17e3` | 2023-06-10 |
| Centerlines (`centerlines/`) | `e61d7f628aff470cb573abc037a186692a165450` | 2023-07-26 |
