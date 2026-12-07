# Python imports
import tarfile
import os, glob, sys
import geopandas as gpd

from oggm.cli.prepro_levels import run_prepro_levels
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
    

fixed_dx = int(sys.argv[1])


def open_tar_shapefile(fpath):
    with tarfile.open(fpath, "r:gz") as tar:
        for member in tar.getmembers():
            if '.shp' in member.path:
                fname = member.path
    shpf = gpd.read_file('tar://' + fpath + '/' + fname)
    # for f in glob.glob( f"{os.path.dirname(fpath)}/*.properties"):
    #     os.remove(f)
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
rgi_file = open_tar_shapefile(fpath)
# rgi_file = rgi_file.iloc[:16]

run_prepro_levels(rgi_version='70', rgi_reg=rgi_reg, border=10,
                  test_rgidf=rgi_file,
                  output_folder=OUTPUT_DIR,
                  working_dir=WORKING_DIR,
                  dem_source='ALL',
                  override_params={
                      'use_intersects': False,
                      'grid_dx_method': 'fixed',
                      'fixed_dx': fixed_dx,
                      'map_proj': 'utm',
                  })

print('+++ OGGM Done')
