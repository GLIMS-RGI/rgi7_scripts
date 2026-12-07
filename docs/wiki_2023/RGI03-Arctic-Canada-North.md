> **Archived page, superseded by the [RGI user guide](https://rgidata.org/user_guide).**
> It describes the RGI7 *alpha* files (2021–2023), not the released RGI 7.0: numbers,
> maps and selections may differ from the final dataset. See [README.md](README.md).

## Outlines

Several updates to RGI6. 

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI03/isrgi6_map.png)

| subm_id       | 635                                                                    | 723                   | 728                                        | 755        | 590                                                                                                     |
|:--------------|:-----------------------------------------------------------------------|:----------------------|:-------------------------------------------|:-----------|:--------------------------------------------------------------------------------------------------------|
| N             | 7                                                                      | 2583                  | 1961                                       | 23         | 653                                                                                                     |
| A             | 128.2                                                                  | 27691.6               | 37675.5                                    | 33.9       | 39842.3                                                                                                 |
| analysts      | Berthier, Bolch, Cogley, Kienholz                                      | Paul, Rastner, White  | Copland, Kochtitzky, Thomson, Zajaczkiwsky | Kochtitzky | Barrand, Burgess, Cawkwell, Copland, Filbert, Gardner, Hartmann, OCallaghan, Paul, Sharp, Wolken, Wyatt |
| submitters    | Cogley                                                                 | Paul                  | Kochtitzky                                 | Kochtitzky | Bolch                                                                                                   |
| release_date  | 2015                                                                   | 2021                  | 2021                                       | 2021       | 2015                                                                                                    |
| geog_area     | Randolph Glacier Inventory; Umbrella RC for merging the RGI into GLIMS | Various (GlobGlacier) | Canada                                     | Canada     | Randolph Glacier Inventory; Umbrella RC for merging the RGI into GLIMS                                  |
| src_date_mode | 1988                                                                   | 1999                  | 1999                                       | 2001       | 1999                                                                                                    |
| src_date_min  | 1988                                                                   | 1999                  | 1999                                       | 2001       | 1999                                                                                                    |
| src_date_max  | 1988                                                                   | 2019                  | 2002                                       | 2001       | 1999                                                                                                    |


590 is RGI6. The other outlines are updates (723, 728), and 635 are seven glaciers on Melville Island (RGI6 outlines there are not available in GLIMS). 755 is a small addition by Will: https://github.com/GLIMS-RGI/rgi7_scripts/issues/34

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI03/inventory_map.png?maxAge=2592000)

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI03/date_hist.png?maxAge=2592000)

## Known issues in 7a

- [x] Some small glaciers missing (reported by Will Kochtitzky: https://github.com/GLIMS-RGI/rgi7_scripts/issues/34)

## Links

- data: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_tar/RGI03.tar.gz
- all GLIMS inventories: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l0_tmp_data/rgi03_inventories.tar.gz
- executed notebook: https://nbviewer.jupyter.org/urls/cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_scripts/workflow/RGI03.ipynb?flush_cache=true

## Reviewed by

- Will Kochtitzky
- 