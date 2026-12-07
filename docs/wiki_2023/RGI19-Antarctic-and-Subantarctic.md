> **Archived page, superseded by the [RGI user guide](https://rgidata.org/user_guide).**
> It describes the RGI7 *alpha* files (2021–2023), not the released RGI 7.0: numbers,
> maps and selections may differ from the final dataset. See [README.md](README.md).

## Outlines

Substantial changes to RGI6, to correct for [georeferencing issues](https://github.com/GLIMS-RGI/rgi7_scripts/issues/61)

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI19/isrgi6_map.png?maxAge=2592002)

| subm_id       | 585                                                                    | 700                                                                                   | 769                                            | 798                                            | 805                                            | 806                                            | 807                                            | 808                                            | 811                                            |
|:--------------|:-----------------------------------------------------------------------|:--------------------------------------------------------------------------------------|:-----------------------------------------------|:-----------------------------------------------|:-----------------------------------------------|:-----------------------------------------------|:-----------------------------------------------|:-----------------------------------------------|:-----------------------------------------------|
| N             | 1795                                                                   | 31                                                                                    | 340                                            | 7                                              | 69                                             | 23                                             | 214                                            | 11                                             | 174                                            |
| A             | 98181.2                                                                | 242.8                                                                                 | 536.8                                          | 2684.6                                         | 6529.7                                         | 2985.6                                         | 1675.4                                         | 43.5                                           | 20568.3                                        |
| analysts      | Berthier, Bliss, Cogley, LeBris, Paul                                  | Castro, Gargantini, Gimenez, Hidalgo, Masiokas, Pecker Marcosig, Pitte, Ruiz, Zalazar | Mabileau, Paul, Rastner                        | Berthier, Lebreton                             | McNabb                                         | McNabb                                         | Cha, Gould, Kochtitzky, Merrill                | Kochtitzky                                     | McNabb                                         |
| submitters    | Bliss                                                                  | Hidalgo                                                                               | Paul                                           | Berthier                                       | McNabb                                         | McNabb                                         | Kochtitzky                                     | Kochtitzky                                     | McNabb                                         |
| release_date  | 2015                                                                   | 2018                                                                                  | 2022                                           | 2022                                           | 2022                                           | 2022                                           | 2022                                           | 2022                                           | 2022                                           |
| geog_area     | Randolph Glacier Inventory; Umbrella RC for merging the RGI into GLIMS | Argentina                                                                             | Kerguelen Island and other Antarctic Periphery | Kerguelen Island and other Antarctic Periphery | Kerguelen Island and other Antarctic Periphery | Kerguelen Island and other Antarctic Periphery | Kerguelen Island and other Antarctic Periphery | Kerguelen Island and other Antarctic Periphery | Kerguelen Island and other Antarctic Periphery |
| src_date_mode | 2003                                                                   | 2011                                                                                  | 2001                                           | 2002                                           | 2000                                           | 2000                                           | 2020                                           | 2021                                           | 2000                                           |
| src_date_min  | 1956                                                                   | 2004                                                                                  | 2001                                           | 2000                                           | 1999                                           | 2000                                           | 1997                                           | 2021                                           | 1999                                           |
| src_date_max  | 2005                                                                   | 2017                                                                                  | 2022                                           | 2002                                           | 2000                                           | 2002                                           | 2020                                           | 2021                                           | 2000                                           |


![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI19/inventory_map.png?maxAge=2592002)

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI19/date_hist.png?maxAge=2592002)

## Known issues in 7a

- [x] Some of the islands have very poor georeferencing: https://github.com/GLIMS-RGI/rgi7_scripts/issues/61
- [x] Small rock outcrops missing in GLIMS (3 km2 in total, no biggie)
- [ ] In general, several outlines in RGI19 still lack divides.

## Links

- data: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_tar/RGI19.tar.gz
- all GLIMS inventories: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l0_tmp_data/rgi19_inventories.tar.gz
- executed notebook: https://nbviewer.jupyter.org/urls/cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_scripts/workflow/RGI19.ipynb?flush_cache=true

## Reviewed by

- Berthier, Etienne
- Bob
- Will