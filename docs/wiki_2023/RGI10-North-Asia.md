> **Archived page, superseded by the [RGI user guide](https://rgidata.org/user_guide).**
> It describes the RGI7 *alpha* files (2021–2023), not the released RGI 7.0: numbers,
> maps and selections may differ from the final dataset. See [README.md](README.md).

## Outlines

Several updates to RGI6. 

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI10/isrgi6_map.png?maxAge=2592002)

| subm_id       | 636                                                                    | 761                                     | 752    | 726        | 763   |
|:--------------|:-----------------------------------------------------------------------|:----------------------------------------|:-------|:-----------|:------|
| N             | 1646                                                                   | 2491                                    | 3001   | 12         | 5     |
| A             | 394.0                                                                  | 929.9                                   | 1245.2 | 73.0       | 0.5   |
| analysts      | Cogley, Earl, Gardner, Raup                                            | Barr, Khromova, Muraviev, Paul, Rastner | Sakai  | Kochtitzky | Arie  |
| submitters    | Cogley                                                                 | Paul                                    | Sakai  | Kochtitzky | Arie  |
| release_date  | 2015                                                                   | 2022                                    | 2018   | 2021       | 2022  |
| geog_area     | Randolph Glacier Inventory; Umbrella RC for merging the RGI into GLIMS | Various (GlobGlacier)                   | Asia   | Canada     | Japan |
| src_date_mode | 2013                                                                   | 2000                                    | 2002   | 1999       | 2019  |
| src_date_min  | 1999                                                                   | 2000                                    | 1996   | 1999       | 2016  |
| src_date_max  | 2013                                                                   | 2016                                    | 2008   | 2000       | 2019  |


- 636 is RGI6
- 752 is GAMDAMv2 - we use it
- 726 is a mapping of a few remaining nominal glaciers on three De Long Islands
- 761 is an update of the Barr inventory for Kamchatka
- 763 are "new" glaciers in Japan 

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI10/inventory_map.png?maxAge=2592002)

We also removed nominal glaciers on Wrangel Island - there does not seem to be glaciers there.

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/RGI10/date_hist.png?maxAge=2592002)

## Known issues in 7a

- possibly some small glaciers in the Sayan Mountains may not have been mapped in GAMDAM v2, but its hard to tell. 
- [x] southern Kamchatka has a few outlines which are not in 743 . is being ingested: https://trello.com/c/t9y3jbGv
- [x] GAMDAM v2 needs to be ingest in GLIMS again: https://github.com/GLIMS-RGI/rgi7_scripts/issues/3

## Links

- data: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_tar/RGI10.tar.gz
- all GLIMS inventories: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l0_tmp_data/rgi10_inventories.tar.gz
- executed notebook: https://nbviewer.jupyter.org/urls/cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_scripts/workflow/RGI10.ipynb?flush_cache=true

## Reviewed by

- Barr, Khromova 