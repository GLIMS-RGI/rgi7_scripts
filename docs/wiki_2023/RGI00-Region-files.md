> **Archived page, superseded by the [RGI user guide](https://rgidata.org/user_guide).**
> It describes the RGI7 *alpha* files (2021–2023), not the released RGI 7.0: numbers,
> maps and selections may differ from the final dataset. See [README.md](README.md).

## Summary of changes

- The southern boundary of RGI region 12 (Caucasus and Middle East) has been shifted south by 2° (from 32°N to 30°N) to encompass a cluster of glaciers which were previously unassigned.
- The region boxes for Alaska used to encompass some Islands in the Eastern hemisphere in the Bering Sea south of Russia and East of Kamtchatka. This box contains no glaciers (probably not for a long time) and it is now removed. 
- The data type of the old `rgi_code` attribute in the O1 region file is now `str` (was `int`). The `rgi_code` now has a leading zero, for example `02` instead of `2`. 
- Region 19 has been renamed to "*Subantarctic and Antarctic Islands*" (was: "*Antarctic and Subantarctic*")
- The polygon of RGI region 19 has been updated to remove antarctic mainland. Potentially, a new RGI region (`20`, "*Antarctic Mainland*") might be used in the future if glaciers are inventoried there.
- All abbreviations in the RGI subregion names have been replaced by their full name (e.g. "East Central" instead of "EC")
- The regions and subregion files now have a field called `long_code` which contains a string representing the full region name, but in lowercase and with underscores (e.g. `02_western_canada_usa`). This field will be used to name the RGI shapefiles.
- The subregion `05-11` `Greenland Ice Sheet` has been removed. It serves no purpose.
- The `WGMS_CODE` column has been deleted from all files.
- `RGI_CODE` is now called like in the RGI7 files: `o1region`, `o2region`
- all columns are lower case

## Known issues in RGI7 region files

- Greenland (RGI05) currently has no subregions. This should be discussed for RGI v7.1
- Some region boundaries are running *through* glacier outlines. If at all possible, it would be preferable for region boundaries to pass through valley floors in order to avoid ambiguities. There is currently no agenda regarding this change.

## Summary of first-order regions

|   o1region | full_name                  | long_code                         |
|-----------:|:---------------------------|:----------------------------------|
|         01 | Alaska                     | 01_alaska                         |
|         02 | Western Canada and USA     | 02_western_canada_usa             |
|         03 | Arctic Canada, North       | 03_arctic_canada_north            |
|         04 | Arctic Canada, South       | 04_arctic_canada_south            |
|         05 | Greenland Periphery        | 05_greenland_periphery            |
|         06 | Iceland                    | 06_iceland                        |
|         07 | Svalbard and Jan Mayen     | 07_svalbard_jan_mayen             |
|         08 | Scandinavia                | 08_scandinavia                    |
|         09 | Russian Arctic             | 09_russian_arctic                 |
|         10 | Asia, North                | 10_asia_north                     |
|         10 | Asia, North                | 10_asia_north                     |
|         11 | Central Europe             | 11_central_europe                 |
|         12 | Caucasus and Middle East   | 12_caucasus_middle_east           |
|         13 | Asia, Central              | 13_asia_central                   |
|         14 | Asia, South West           | 14_asia_south_west                |
|         15 | Asia, South East           | 15_asia_south_east                |
|         16 | Low Latitudes              | 16_low_latitudes                  |
|         17 | Southern Andes             | 17_southern_andes                 |
|         18 | New Zealand                | 18_new_zealand                    |
|         19 | Antarctic and Subantarctic | 19_subantarctic_antarctic_islands |


## Links

- region files: https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/00_rgi70_regions
- executed notebook: https://nbviewer.jupyter.org/urls/cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_scripts/workflow/preprocessing/01_rgi7_reg_files.ipynb?flush_cache=true
