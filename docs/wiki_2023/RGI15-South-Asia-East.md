> **Archived page, superseded by the [RGI user guide](https://rgidata.org/user_guide).**
> It describes the RGI7 *alpha* files (2021–2023), not the released RGI 7.0: numbers,
> maps and selections may differ from the final dataset. See [README.md](README.md).

## Outlines

We use GAMDAM v2 everywhere, except for the Khumbu region where a few updates by Tobias Bolch are available.

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI15/isrgi6_map.png?maxAge=2592001)

| subm_id       | 752     | 765         |
|:--------------|:--------|:------------|
| N             | 18578   | 9           |
| A             | 15964.1 | 85.3        |
| analysts      | Sakai   | Bolch       |
| submitters    | Sakai   | Bolch       |
| release_date  | 2018    | 2022        |
| geog_area     | Asia    | Khumbu Area |
| src_date_mode | 2005    | 2000        |
| src_date_min  | 1989    | 1999        |
| src_date_max  | 2013    | 2001        |



![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI15/inventory_map.png?maxAge=2592001)

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI15/date_hist.png?maxAge=2592001)

## Known issues in 7a

- [x] Several entities wrongly merged. GLIMS will re-ingest entire GAMDAM: https://github.com/GLIMS-RGI/rgi7_scripts/issues/3
- [x] Khumbu can need an update: https://github.com/GLIMS-RGI/rgi7_scripts/issues/50

## Links

- data: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_tar/RGI15.tar.gz
- all GLIMS inventories: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l0_tmp_data/rgi15_inventories.tar.gz
- executed notebook: https://nbviewer.jupyter.org/urls/cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_scripts/workflow/RGI15.ipynb?flush_cache=true

## Reviewed by

- Tobias Bolch