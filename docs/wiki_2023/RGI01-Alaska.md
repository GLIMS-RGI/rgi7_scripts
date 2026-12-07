> **Archived page, superseded by the [RGI user guide](https://rgidata.org/user_guide).**
> It describes the RGI7 *alpha* files (2021–2023), not the released RGI 7.0: numbers,
> maps and selections may differ from the final dataset. See [README.md](README.md).

## Outlines

Equivalent to RGI6, except:
- in Kenai where we use a new inventory
- a group of glaciers we forgot in previous versions
- Northernmost glacier

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI01/isrgi6_map.png?maxAge=2592002)

| subm_id       | 624                                                                                       | 756                                                                                       | 809             | 766    | 810                                                                                             |
|:--------------|:------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------|:----------------|:-------|:------------------------------------------------------------------------------------------------|
| N             | 25305                                                                                     | 3                                                                                         | 1737            | 42     | 424                                                                                             |
| A             | 82291.9                                                                                   | 7.1                                                                                       | 4120.4          | 10.7   | 277.6                                                                                           |
| analysts      | Beedle, Berthier, Bolch, Burgess, Cogley, Forster, Giffen, Hall, Kienholz, LeBris, Manley | Beedle, Berthier, Bolch, Burgess, Cogley, Forster, Giffen, Hall, Kienholz, LeBris, Manley | Paul, Yang      | McNabb | Beedle, Berthier, Bolch, Burgess, Cogley, Forster, Giffen, Hall, Kienholz, LeBris, Manley, Paul |
| submitters    | Cogley                                                                                    | Bolch                                                                                     | Yang            | McNabb | Paul                                                                                            |
| release_date  | 2015                                                                                      | 2021                                                                                      | 2022            | 2020   | 2023                                                                                            |
| geog_area     | Randolph Glacier Inventory; Umbrella RC for merging the RGI into GLIMS                    | Randolph Glacier Inventory; Umbrella RC for merging the RGI into GLIMS                    | Kenai Peninsula | Alaska | Randolph Glacier Inventory; Umbrella RC for merging the RGI into GLIMS                          |
| src_date_mode | 2010                                                                                      | 2010                                                                                      | 2005            | 1999   | 2007                                                                                            |
| src_date_min  | 2000                                                                                      | 2010                                                                                      | 2005            | 1999   | 2000                                                                                            |
| src_date_max  | 2011                                                                                      | 2010                                                                                      | 2007            | 1999   | 2007                                                                                            |

The 624 inventory are outlines from RGI6. The 756 inventory are outlines that needed correction in GLIMS (i.e. same data). The 766 inventory are new outlines for [previously uncharted glaciers](https://github.com/GLIMS-RGI/rgi7_scripts/issues/41). The 809 inventory is an update for the Kenai Peninsula. The 810 outlines are an update for a range in the north of Alaska.

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI01/inventory_map.png?maxAge=2592002)

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI01/date_hist.png?maxAge=2592002)

## Known issues in 7a

- [x] two outlines (multipolygon) are [wrongly merged](https://github.com/GLIMS-RGI/glims_issue_tracker/issues/5) in GLIMS 
- [x] In the correction process another outline disappeared. Trello card: https://trello.com/c/9yUMSONP/186-new-missing-geometry-in-alaska
- [x] A few outlines are missing: https://github.com/GLIMS-RGI/rgi7_scripts/issues/41 

## Links

- data: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_tar/RGI01.tar.gz
- all GLIMS inventories: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l0_tmp_data/rgi01_inventories.tar.gz
- executed notebook: https://nbviewer.jupyter.org/urls/cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_scripts/workflow/RGI01.ipynb?flush_cache=true

## Reviewed by

- Bob McNabb  
