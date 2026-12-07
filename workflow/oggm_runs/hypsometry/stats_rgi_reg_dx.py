# Python imports
# Python imports
import os
import glob
import sys
import pandas as pd
import geopandas as gpd
import tarfile

from oggm import workflow, cfg, tasks, utils
from oggm.shop import rgitopo
from oggm.utils import gettempdir, compile_glacier_statistics, compile_glacier_hypsometry
from oggm.shop.rgitopo import dem_quality_check

# Local working directory (where OGGM will write its output)
WORKING_DIR = os.environ.get('OGGM_WORKDIR', '')
if not WORKING_DIR:
    raise RuntimeError('Need a working dir')
utils.mkdir(WORKING_DIR)

OUTPUT_DIR = os.environ.get('OGGM_OUTDIR', '')
if not OUTPUT_DIR:
    raise RuntimeError('Need an output dir')
utils.mkdir(OUTPUT_DIR)

rgi_reg = os.environ.get('OGGM_RGI_REG', '')
if rgi_reg not in ['{:02d}'.format(r) for r in range(1, 20)]:
    raise RuntimeError('Need an RGI Region')
    
fixed_dx = int(sys.argv[1])

cfg.initialize(logging_level='WARNING')
cfg.PARAMS['use_multiprocessing'] = True
cfg.PARAMS['continue_on_error'] = True
cfg.PATHS['working_dir'] = WORKING_DIR


def open_tar_shapefile(fpath):
    with tarfile.open(fpath, "r:gz") as tar:
        for member in tar.getmembers():
            if '.shp' in member.path:
                fname = member.path
    shpf = gpd.read_file('tar://' + fpath + '/' + fname)
    for f in glob.glob( f"{os.path.dirname(fpath)}/*.properties"):
        os.remove(f)
    return shpf

base_url = 'https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l4_rgi7b0_tar/RGI2000-v7.0-G-{}.tar.gz'

files = {
    '01': '01_alaska',
    '02': '02_western_canada_usa',
    '03': '03_arctic_canada_north',
    '04': '04_arctic_canada_south',
    '05': '05_greenland_periphery',
    '06': '06_iceland',
    '07': '07_svalbard_jan_mayen',
    '08': '08_scandinavia',
    '09': '09_russian_arctic',
    '10': '10_asia_north',
    '10': '10_asia_north',
    '11': '11_central_europe',
    '12': '12_caucasus_middle_east',
    '13': '13_asia_central',
    '14': '14_asia_south_west',
    '15': '15_asia_south_east',
    '16': '16_low_latitudes',
    '17': '17_southern_andes',
    '18': '18_new_zealand',
    '19': '19_subantarctic_antarctic_islands',
}

fpath = utils.file_downloader(base_url.format(files[rgi_reg]))
rgi_reg_df = open_tar_shapefile(fpath)
# rgi_reg_df = rgi_reg_df.iloc[:16]

base_url = f'https://cluster.klima.uni-bremen.de/~fmaussion/runs/rgi7_rgitopo/RGI70_{fixed_dx}m'
gdirs = workflow.init_glacier_directories(rgi_reg_df,
                                          prepro_border=10,
                                          prepro_base_url=base_url,
                                          from_prepro_level=1,
                                          prepro_rgi_version='70')

out = workflow.execute_entity_task(dem_quality_check, gdirs)
cov_stats = pd.DataFrame([o for o in out if o is not None])
fp = os.path.join(OUTPUT_DIR, f'dem_statistics_rgi{rgi_reg}.csv')
cov_stats.to_csv(fp, index=False)

# for dem_source in utils.DEM_SOURCES:
#     workflow.execute_entity_task(rgitopo.select_dem_from_dir, gdirs,
#                                  dem_source=dem_source,
#                                  keep_dem_folders=True)
#     workflow.execute_entity_task(tasks.simple_glacier_masks, gdirs, write_hypsometry=True)
#     fp = os.path.join(OUTPUT_DIR, f'hypsometry_rgi{rgi_reg}_{dem_source}.csv')
#     dfh = compile_glacier_hypsometry(gdirs, path=fp, add_column=('dem_source', dem_source))
#     fp = os.path.join(OUTPUT_DIR, f'glacier_statistics_rgi{rgi_reg}_{dem_source}.csv')
#     dfs = compile_glacier_statistics(gdirs, path=fp)

print('+++ OGGM Done')
