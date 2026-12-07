> **Archived page, superseded by the [RGI user guide](https://rgidata.org/user_guide).**
> It describes the RGI7 *alpha* files (2021–2023), not the released RGI 7.0: numbers,
> maps and selections may differ from the final dataset. See [README.md](README.md).

## Outlines

Same outlines as in RGI6 (in Northern Norway new outlines were available, but we decided to not update the old ones for consistency).

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI08/isrgi6_map.png?maxAge=2592001)

| subm_id       | 611                  | 812                   |
|:--------------|:---------------------|:----------------------|
| N             | 3142                 | 269                   |
| A             | 2674.9               | 273.0                 |
| analysts      | Andreassen, Winsvold | Brown, Frank, Hansson |
| submitters    | Winsvold             | Frank                 |
| release_date  | 2012                 | 2023                  |
| geog_area     | Norway               | Sweden                |
| src_date_mode | 2006                 | 2002                  |
| src_date_min  | 1999                 | 1999                  |
| src_date_max  | 2006                 | 2002                  |


![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI08/inventory_map.png?maxAge=2592001)

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI08/date_hist.png?maxAge=2592001)

## Known issues in 7a

- [x] Outlines at the Norway / Sweden border follow country boundaries: https://github.com/GLIMS-RGI/rgi7_scripts/issues/26 ,  https://trello.com/c/gprXN5RU
- [ ] Outlines in Sweden have a projection shift of 100-200 m: https://github.com/GLIMS-RGI/rgi7_scripts/issues/36 

## Links

- data: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_tar/RGI08.tar.gz
- all GLIMS inventories: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l0_tmp_data/rgi08_inventories.tar.gz
- executed notebook: https://nbviewer.jupyter.org/urls/cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_scripts/workflow/RGI08.ipynb?flush_cache=true

## Reviewed by

- Erik Mannerfelt @erikmannerfelt 
- 