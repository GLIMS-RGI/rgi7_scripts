# Scripts used to generate the Randolph Glacier Inventory version 7.0 (archived)

> **This repository is archived.** It holds the code that built version 7.0 of the
> Randolph Glacier Inventory (RGI), released in September 2023. It is kept as a record
> of how the dataset was made and is no longer maintained.
>
> - RGI 7.1 is built with a new, simpler workflow that starts from the published 7.0
>   files: [GLIMS-RGI/rgi71_scripts](https://github.com/GLIMS-RGI/rgi71_scripts).
> - Please report problems with the dataset in the
>   [RGI issue tracker](https://github.com/GLIMS-RGI/rgi_issue_tracker).

## Data and documentation

- **RGI 7.0 dataset**: RGI 7.0 Consortium, 2023. Randolph Glacier Inventory - A Dataset
  of Global Glacier Outlines, Version 7.0. Boulder, Colorado USA. NSIDC: National Snow
  and Ice Data Center. <https://doi.org/10.5067/f6jmovy5navz>
- **User guide**: <https://rgidata.org/user_guide>
- **Data used and produced by these scripts** (GLIMS download of May 2023, region
  files, selection masks, alpha and beta files, raw hypsometry and centerlines):
  archive on Zenodo, DOI to be added. They are also online at
  <https://cluster.klima.uni-bremen.de/~fmaussion/rgi7/rgi7_data/> (older links under
  `~fmaussion/misc/rgi7_data/` point to the same folder).

## How RGI 7.0 was made

Unlike earlier versions, RGI 7.0 is a subset of the [GLIMS](https://www.glims.org)
database. For each region, the notebooks in this repository choose which GLIMS
submissions to use, then add the RGI attributes. Outline corrections were made in GLIMS
first, and picked up by the scripts at the next download.

- **June to December 2021**: download of GLIMS per region, conversion to the RGI format,
  and one selection notebook per region.
- **December 2021 to July 2022**: community review of the "alpha" files, documented
  region by region in a wiki (now in [docs/wiki_2023](docs/wiki_2023)) and in the
  [issues of this repository](https://github.com/GLIMS-RGI/rgi7_scripts/issues?q=is%3Aissue).
  New inventories were added for several regions (for example High Mountain Asia,
  Arctic Canada South and the Southern Andes), and many outlines were corrected in GLIMS.
- **July 2022 to January 2023**: remapping of the many poorly georeferenced outlines in
  region 19 (Subantarctic and Antarctic Islands).
- **February to August 2023**: last GLIMS download (May 2023), removal of overlaps
  between outlines, attributes, hypsometry and centerlines (with OGGM), glacier complex
  and intersects products.
- **19 September 2023**: release at NSIDC.
- **November 2023**: corrected links to RGI 6.0 (see "Known issues" below).

## Workflow

![RGI Workflow](img/workflow_rgi.png)

The data levels in the last column are folders of the data archive.

| Step | Code | Output |
| --- | --- | --- |
| RGI region files, updated from RGI 6.0 | [preprocessing/01_rgi7_reg_files](workflow/preprocessing/01_rgi7_reg_files.ipynb) | `00_rgi70_regions` |
| Download of all GLIMS outlines, per region | [preprocessing/02_l0_download_from_glims](workflow/preprocessing/02_l0_download_from_glims.ipynb) | `l0_from_glims` |
| Conversion of GLIMS polygons to RGI polygons (with interiors) | [preprocessing/03_l1_interiors](workflow/preprocessing/03_l1_interiors.ipynb) | `l1_with_interiors` |
| Selection of the outlines within each region | [preprocessing/04_l2_select_and_zip](workflow/preprocessing/04_l2_select_and_zip.ipynb) | `l2_sel_reg` |
| Choice of the GLIMS submissions per region ("alpha") | [RGI01](workflow/RGI01.ipynb) to [RGI19](workflow/RGI19.ipynb) | `l3_rgi7a` |
| IDs, regions, attributes, links to RGI 6.0, glacier complex and intersects products ("beta0") | [postprocessing/alpha_to_beta](workflow/postprocessing/alpha_to_beta) | `l4_rgi7b0` |
| Per-glacier DEMs, hypsometry and topographic attributes (OGGM) | [oggm_runs](workflow/oggm_runs), [postprocessing/beta0_to_beta1](workflow/postprocessing/beta0_to_beta1) | `l5_rgi7b1` |
| Centerlines and terminus positions (OGGM) | [oggm_runs](workflow/oggm_runs), [postprocessing/beta1_to_beta2](workflow/postprocessing/beta1_to_beta2) | `l7_rgi7bf` |
| Corrected links to RGI 6.0, after the release | [postprocessing/recompute_links_after_release](workflow/postprocessing/recompute_links_after_release) | `rgi7_rgi6_links` |

Each postprocessing step is a template notebook (`*_tpl.ipynb`) run for every region
with [papermill](https://papermill.readthedocs.io) (`*_papermill.ipynb`). The attributes
are defined in the `rgi7_*_metadata.json` files. The figures and tables of the user
guide come from [postprocessing/plots_for_doc](workflow/postprocessing/plots_for_doc).

**The notebooks are stored with their outputs**: they show what was run for RGI 7.0,
with the figures and tables produced at the time (May to November 2023). Exceptions:

- the templates and papermill drivers are stored without outputs: their executed
  copies are the per-region notebooks (for example `alpha_to_beta_RGI01.ipynb`);
- `plots_for_doc/global_overview_maps` and `global_overview_stats` show a re-run of
  March 2026 (same code, same data);
- the notebooks in [workflow/legacy](workflow/legacy) are earlier versions that were not
  used for the final files.

## Can it be re-run?

Not as is. The workflow depends on the content of the GLIMS database in May 2023 (kept
in the data archive), on paths of the computing cluster of the University of Bremen, on
Python environments of 2023 (mostly Python 3.10), and on the OGGM versions of that time
(listed in [workflow/oggm_runs](workflow/oggm_runs)). The notebooks document the method;
they are not a ready-to-use pipeline.

## Known issues

- The links between RGI 7.0 and RGI 6.0 outlines published with RGI 7.0 are wrong
  (overlaps smaller than 200 km² instead of 200 m² were discarded, and the links were
  computed per region instead of globally):
  [rgi_issue_tracker#41](https://github.com/GLIMS-RGI/rgi_issue_tracker/issues/41).
  Corrected files, computed in November 2023 with
  [recompute_links_after_release](workflow/postprocessing/recompute_links_after_release):
  <https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/rgi7_rgi6_links/>.
- Other problems of the published files (`.ipynb_checkpoints` folders in the zip files,
  3D geometries, six invalid geometries…) are listed in the
  [RGI 7.1 milestone](https://github.com/GLIMS-RGI/rgi_issue_tracker/milestone/1) of
  the issue tracker. They are addressed in RGI 7.1, not here.

## Repository content

- [workflow/preprocessing](workflow/preprocessing): download from GLIMS and conversion
  to RGI polygons.
- [workflow/RGI01.ipynb](workflow/RGI01.ipynb) … `RGI19.ipynb`: regional selection of
  the outlines.
- [workflow/postprocessing](workflow/postprocessing): attributes, products, plots and
  the post-release link correction.
- [workflow/oggm_runs](workflow/oggm_runs): OGGM scripts (slurm jobs) for DEMs,
  hypsometry and centerlines.
- [workflow/legacy](workflow/legacy): earlier versions of some regional notebooks.
- `workflow/utils.py`: shared functions. `workflow/overlaps_helpers.py`: removal of
  overlaps between outlines and links to RGI 6.0, by Ethan Welty (from
  [ezwelty/rgi_links](https://github.com/ezwelty/rgi_links)).
- [docs/wiki_2023](docs/wiki_2023): the former wiki of this repository, with one page
  per region from the alpha phase. Outdated: the
  [RGI user guide](https://rgidata.org/user_guide) supersedes it.

## Contributors

The code was written by Fabien Maussion, with contributions from Francesc Roura
Adserias (regions 05, 11 and 17), Patrick Schmitt (glacier complex and intersects
products), Ethan Welty (`overlaps_helpers.py`: removal of overlaps, links to RGI 6.0) and Bob McNabb (plots of
the surge-type attribute). The dataset itself is the work of many more people: see the
[list of contributors](https://rgidata.org/user_guide/appendix/contributors.html) in
the user guide.

## License

Code: BSD 3-Clause (see [LICENSE.txt](LICENSE.txt)).
Data (RGI): CC BY 4.0.
