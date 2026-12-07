> **Archived page, superseded by the [RGI user guide](https://rgidata.org/user_guide).**
> It describes the RGI7 *alpha* files (2021–2023), not the released RGI 7.0: numbers,
> maps and selections may differ from the final dataset. See [README.md](README.md).

## Outlines

Same outlines as in RGI6 except for Northeast Greenland where we have a new submission. **Connectivity levels 2 are filtered out.**

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI05/isrgi6_map.png?maxAge=2592000)

| subm_id       | 751                                                                    | 729           |
|:--------------|:-----------------------------------------------------------------------|:--------------|
| N             | 19173                                                                  | 715           |
| A             | 87137.8                                                                | 3233.0        |
| analysts      | Bolch, Howat, LeBris, Moelg, Negrete, Paul, Rastner                    | Paul, Rastner |
| submitters    | Cogley                                                                 | Paul          |
| release_date  | 2014                                                                   | 2021          |
| geog_area     | Randolph Glacier Inventory; Umbrella RC for merging the RGI into GLIMS | Greenland     |
| src_date_mode | 2001                                                                   | 1978          |
| src_date_min  | 1994                                                                   | 1978          |
| src_date_max  | 2010                                                                   | 1978          |

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI05/inventory_map.png?maxAge=2592000)

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI05/date_hist.png?maxAge=2592000)

## Known issues in 7a

- [x] Large issue with rock outcrops in GLIMS: https://github.com/GLIMS-RGI/rgi7_scripts/issues/11 . This leads to an overestimated area of about 561 km²

## Links

- data: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_tar/RGI05.tar.gz
- all GLIMS inventories: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l0_tmp_data/rgi05_inventories.tar.gz
- executed notebook: https://nbviewer.jupyter.org/urls/cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_scripts/workflow/RGI05.ipynb?flush_cache=true

## Reviewed by

- 