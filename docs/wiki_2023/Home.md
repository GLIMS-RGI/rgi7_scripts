> **Archived page, superseded by the [RGI user guide](https://rgidata.org/user_guide).**
> It describes the RGI7 *alpha* files (2021–2023), not the released RGI 7.0: numbers,
> maps and selections may differ from the final dataset. See [README.md](README.md).

You will find a detailed description of each region and links to the files / script on the table of contents on the right of this page.

**Important!** These data and numbers are **prefinal**. We will only accept corrections of obvious, crude problems in the inventories. 

Download the current RGI7 (beta v0, with unpopulated "RGI-like" attributes): https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l5_rgi7b0_tar

## RGI7 beta v0 status (prefinal)

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/global_map.png?maxAge=2592002)
*Figure 1: map of glacier locations, with newly inventoried glaciers marked in red.* 

*Table 1: number of glaciers and glacier area per RGI region:*

| O1Region   |   Area RGI6 |   Area RGI7 |   Diff A (%) |   N RGI6 |   N RGI7 |   Diff N (%) |
|:-----------|------------:|------------:|-------------:|---------:|---------:|-------------:|
| 01         |       86724 |       86735 |          0   |    27108 |    27149 |          0.2 |
| 02         |       14524 |       14530 |          0   |    18855 |    18859 |          0   |
| 03         |      105110 |      105371 |          0.2 |     4556 |     5227 |         14.7 |
| 04         |       40888 |       40530 |         -0.9 |     7415 |    10934 |         47.5 |
| 05         |       89717 |       90370 |          0.7 |    19306 |    19888 |          3   |
| 06         |       11059 |       11059 |          0   |      568 |      568 |          0   |
| 07         |       33958 |       33958 |          0   |     1615 |     1667 |          3.2 |
| 08         |        2949 |        2949 |          0   |     3417 |     3413 |         -0.1 |
| 09         |       51591 |       51595 |          0   |     1069 |     1069 |          0   |
| 10         |        2410 |        2642 |          9.6 |     5151 |     7155 |         38.9 |
| 11         |        2092 |        2124 |          1.5 |     3927 |     4087 |          4.1 |
| 12         |        1306 |        1406 |          7.6 |     1888 |     2276 |         20.6 |
| 13         |       49303 |       50344 |          2.1 |    54429 |    75614 |         38.9 |
| 14         |       33568 |       33075 |         -1.5 |    27988 |    37563 |         34.2 |
| 15         |       14734 |       16049 |          8.9 |    13119 |    18587 |         41.7 |
| 16         |        2340 |        1928 |        -17.6 |     2939 |     3698 |         25.8 |
| 17         |       29429 |       27675 |         -6   |    15908 |    30700 |         93   |
| 18         |        1161 |         886 |        -23.7 |     3537 |     3018 |        -14.7 |
| 19         |      132867 |      132708 |         -0.1 |     2752 |     2946 |          7   |
| Global     |      705738 |      705941 |          0   |   215547 |   274418 |         27.3 |

RGI7 is a considerable improvement in many regions of the world, most of them having been entirely remapped. There are no "nominal glaciers" left (glaciers without outlines), and crude errors in several regions (e.g. RGI12) have been addressed. For a description of the changes, visit each region's respective wiki page. In addition to quality, the proximity of the RGI date to the target year 2000 has been improved.

*Table 2: proximity of the inventory date to target year 2000:*

|                   |   RGI6 (%) |   RGI7 (%) |
|:------------------|-----------:|-----------:|
| 2000 ± 2 years    |       48.9 |       57.8 |
| 2000 ± 2-5 years  |       15.9 |       18.4 |
| 2000 ± 5-10 years |       27   |       19.7 |
| > 2000 ± 10 years |        8.2 |        4.1 |

A striking figure of the new RGI7 is the 30% increase in the number of glaciers, in some regions even a doubling (RGI17). This is perhaps one of the best proof of improvement in the inventory, with the newly mapped small ice bodies partially closing the "gap" of the [uncharted small glaciers](https://www.nature.com/articles/s41586-018-0687-9).

![image](https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l3_rgi7a_plots/global_histogram.png?maxAge=2592001)
*Figure 2: histogram of glacier size categories.* 

*Table 3: glacier numbers per size category:*

|            |   RGI6 (N) |   RGI6 (%) |   RGI7 (N) |   RGI7 (%) |
|:-----------|-----------:|-----------:|-----------:|-----------:|
| < 1 km²    |     170591 |      79.14 |     229693 |      83.7  |
| 1-10 km²   |      38040 |      17.65 |      38001 |      13.85 |
| 10-100 km² |       5954 |       2.76 |       5763 |       2.1  |
| > 100 km²  |        962 |       0.45 |        961 |       0.35 |
| Total      |     215547 |     100    |     274418 |     100    |



## RGI generation workflow

Each RGI region is created in one script (a Jupyter Notebook). All regions contain more or less the same steps, which can be briefly described as such:
1. **Read ALL outlines** out of GLIMS (see [preprocessing](https://github.com/GLIMS-RGI/rgi7_scripts#01-pre-processing-workflow) for more details about how we fetch GLIMS data). These outlines are already cropped to the region of interest.
2. We provide an **overview of the content**: this is a list of the different inventories  and submissions to GLIMS, with information about total area covered and who submitted and generated the outlines. Since this information is often not enough, what we do next is to store each inventory in a separate file for manual checks in qGIS.
3. **Outline selection.** Here we based our decisions based on recommendations from the community (for example, the consensus is that GAMDAM v2 is the best inventory for HMA) or, when these recommendations were not applicable we fall back to reproducing RGI6. The outline selection in practice can be either trivial (one inventory per region or subregion, no overlap) or more complex (inventories overlap). In the latter case, we use additional region polygons (drawn in qGIS and stored as a shapefile) to help the process of a specific inventory for a subregion and then discard the others.
4. **Sanity checks and plots**: this is mostly to write the documentation in this wiki - the plots and tables are then copied in here.
5. **Quantitative quality checks**: we compare the generated data to the reference inventories: e.g. RGI6 where the outlines did not change and, when possible, the original inventory that was submitted to GLIMS. This step is necessary because several things can go wrong either in the GLIMS ingest procedure, our in our preprocessing workflow. We can almost never guarantee a 1 to 1 equivalence to the original inventory, but we try. When we do not succeed, we [open an issue](https://github.com/GLIMS-RGI/rgi7_scripts/issues) about the problem.

## How to contribute

See [the review instructions](https://github.com/GLIMS-RGI/rgi7_scripts/wiki/Contribute-to-the-review-process-of-RGI7-alpha).
