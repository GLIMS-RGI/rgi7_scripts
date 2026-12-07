# Python imports
import zipfile
import os, glob, sys
import geopandas as gpd

from oggm import workflow, cfg, tasks, utils
from oggm.shop import rgitopo
from oggm import utils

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

def open_zip_shapefile(fpath, exclude_pattern='', include_pattern=''):
    with zipfile.ZipFile(fpath, "r") as z:
        for f in z.filelist:
            if f.filename.endswith('.shp'):
                if exclude_pattern and exclude_pattern in f.filename:
                    continue
                if include_pattern and include_pattern not in f.filename:
                    continue
                fname = f.filename

    shpf = gpd.read_file('zip://' + fpath + '/' + fname)
    for f in glob.glob(f"{os.path.dirname(fpath)}/*.properties"):
        os.remove(f)

    return shpf

base_url = 'https://cluster.klima.uni-bremen.de/~fmaussion/misc/rgi7_data/l5_rgi7b1_zip/RGI2000-v7.0-G-{}.zip'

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
'10': '10_north_asia',
'11': '11_central_europe',
'12': '12_caucasus_middle_east',
'13': '13_central_asia',
'14': '14_south_asia_west',
'15': '15_south_asia_east',
'16': '16_low_latitudes',
'17': '17_southern_andes',
'18': '18_new_zealand',
'19': '19_subantarctic_antarctic_islands',
}


fpath = utils.file_downloader(base_url.format(files[rgi_reg]))
rgi_file = open_zip_shapefile(fpath)
# rgi_file = rgi_file.iloc[:16]

cfg.initialize(logging_level='ERROR')
cfg.PARAMS['use_multiprocessing'] = True
cfg.PARAMS['continue_on_error'] = True
cfg.PARAMS['clip_dem_to_zero'] = False
cfg.PATHS['working_dir'] = WORKING_DIR

base_url = f'https://cluster.klima.uni-bremen.de/~fmaussion/runs/rgi7_rgitopo/RGI70_vardx'
gdirs = workflow.init_glacier_directories(rgi_file,
                                          prepro_border=10,
                                          prepro_base_url=base_url,
                                          from_prepro_level=1,
                                          prepro_rgi_version='70')

workflow.execute_entity_task(rgitopo.select_dem_from_dir, gdirs,
                             dem_source='RGI')
workflow.execute_entity_task(tasks.glacier_masks, gdirs)
workflow.execute_entity_task(tasks.compute_centerlines, gdirs)

# for before in [0.75]:
#     for corner in [5]:
#         for after in [0.05, 0.1]:
#             opath = os.path.join(OUTPUT_DIR, f'centerlines_rgi{rgi_reg}_b{before:.1f}c{corner}a{after:.2f}.shp')
#             utils.write_centerlines_to_shape(gdirs, to_tar=True,
#                                              ensure_exterior_match=True,
#                                              simplify_line_before=before,
#                                              corner_cutting=corner,
#                                              simplify_line_after=after,
#                                              path=opath)

opath = os.path.join(OUTPUT_DIR, f'centerlines_rgi{rgi_reg}.shp')
utils.write_centerlines_to_shape(gdirs, to_tar=True,
                                 ensure_exterior_match=True,
                                 simplify_line_before=0.75,
                                 corner_cutting=3,
                                 simplify_line_after=0,
                                 path=opath)

print('+++ OGGM Done')
