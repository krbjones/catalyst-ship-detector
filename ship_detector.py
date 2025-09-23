# needs: batch for a folder, export only results, delete intermediates, add_time_date_attributes to ships, estimate heading attribute

import time
start = time.time()

import os
import fnmatch
import re
from pci.saringest import saringest
from pci.ortho import ortho
from pci.pcimod import pcimod
from pci.fle import fle
from pci.pyramid import pyramid
from pci.expolras import expolras
from pci.crcentroid import crcentroid
from pci.poly2bit import poly2bit
from pci.burnmask import burnmask
from pci.pcimod import pcimod

grd_dir = r"C:/Data_001/Poland_Defense/input_GRD"
input_dir = r"C:/Data_001/Poland_Defense/outputs"

input_files_list = []

for r, d, f in os.walk(grd_dir):
    for file in fnmatch.filter(f, "*.safe"):
        print ("found valid input file: ", file)
        input_files_list.append(os.path.join(r, file))

print (input_files_list[0])
print (input_files_list[1])

##### IMAGE 1
# Source files:
grd_raw_file = input_files_list[0]
grd_ingested_file = r"C:/Data_001/Poland_Defense/outputs/20250821.pix"
land_mask= r"C:\Data_001\Poland_Defense\Landsat\land_mask.pix"

print ("Processing............")
print ("Input GRD File:", grd_raw_file)
print ("Ingested file path:", grd_ingested_file)
print ("Land Mask:", land_mask)

# SARINGEST Import
# dbiw = []
dbiw = [9000,1800,5000,5000]
poption = 'NEAR'
dblayout = 'BAND'
calibtyp = 'NONE'
saringest(grd_raw_file, grd_ingested_file, dbiw, poption, dblayout, calibtyp)

# ORTHO
mfile = grd_ingested_file
dbic = []
mmseg = [4]
dbiw = []
srcbgd = ""
ortho_export = r"C:/Data_001/Poland_Defense/outputs/o20250821.pix"
ftype = "PIX"
foptions = ""
outbgd = []
ulx = ""
uly = ""
lrx = ""
lry = ""
edgeclip = []
tipostrn = ""
mapunits = ""
bxpxsz = ""
bypxsz = ""
filedem = r"C:\Data_001\Poland_Defense\DEM\DEM_COP30.tif"
dbec = []
backelev = []
elevref = ""
elevunit = ""
elfactor = []
proc = ""
sampling = []
resample = ""

ortho( mfile, dbic, mmseg, dbiw, srcbgd, ortho_export, ftype, foptions, outbgd,
ulx, uly, lrx, lry, edgeclip, tipostrn, mapunits, bxpxsz, bypxsz,
filedem, dbec, backelev, elevref, elevunit, elfactor, proc, sampling,
resample )

# Create image channel
file		=	ortho_export
pciop		=	'ADD'
pcival		=	[0,0,2,0,0,0]

pcimod( file,pciop,pcival )

# Apply Lee Filter
file	=	ortho_export
dbic	=	[1]	# channel to be filtered
dboc	=	[3]	# filtered results
flsz	=	[7]	# specifies a 7x7 filter
noise	=	'BOTH'	# multiplicative noise
noisevar	=	[]	# noise variance
nlook	=	[]	# number of looks; defaults to 1.0
addmean	=	[]	# ignore additive mean
mulmean	=	[]	# defaulted to 1.0.
thrvar	=	[]	# ignore variance threshold
mask	=	[]	# process only this subset
imagefmt	=	''	# amplitude image format

fle( file, dbic, dboc, flsz, noise,noisevar, 
     nlook,addmean,mulmean,thrvar,mask, imagefmt )


# build pyramids
file	=	ortho_export
dboc	=	[]	# build an image pyramid for each image in the file
force	=	""	# default, no forced replacement of existing levels
olevels	=	[]	# default overview levels (2, 4, 8)
poption	=	"AVER"	# average resampling

# get land mask
fili     = land_mask       # input polygon file
dbvs     = [2]               # polygon layer
filo     = ortho_export    # output file to be created
dbsd     = ''                # use default, "Bitmap polygons gridded from vector"
pixres   = []           # make 10 meter square pixels
ftype    = ""             # output format type
foptions = ""                # output options

poly2bit( fili, dbvs, filo, dbsd, pixres, ftype, foptions )

# burnmask into raster
fili = ortho_export         # input raster
dbic = [3]                # default, process all channels
mask = [2]               # use first segment as the mask
maskfile = ''  # mask file
burnval = [32768]            # set masked pixels to 0
inclus = "yes"           # inclusive mask
filo = ortho_export       # output file to be created
dboc =  [4]               # default, creating output file
ftype = ''               # default, use PIX
foptions = ''            # default, no options

burnmask( fili, dbic, mask, maskfile, burnval, inclus, filo, dboc, ftype, foptions )

# extract ships through EXPOLRAS
FILI	=	ortho_export
DBIC	=	[4]
THRTYPE	=	"PixelValue"
TVAL	=	[150]
AREAVAL	=	[5.0]	# only features larger than X pixels are retained
COMPVAL	=	[]
FILO	=	ortho_export
FTYPE	=	""
FOPTIONS	=	""

expolras( FILI, DBIC, THRTYPE, TVAL, AREAVAL, COMPVAL, FILO, FTYPE, FOPTIONS )

# make a centroid with the ship detection locations
fili          =  ortho_export
filo          =  ortho_export
dbvs          = [3] 	# Uses DBIC
dbic          =  []	# Uses channel 2
srcattr       = "" 	# Default is "COPY"
centroid  = "" 	# Default is "Polygons"

crcentroid( fili, filo, dbvs, dbic, srcattr, centroid )

#remove unwanted channels
file		=	ortho_export
pciop		=	'DEL'
pcival		=	[1,2,3]
pcimod( file,pciop,pcival )

#Process image #2
# Source files:
grd_raw_file = input_files_list[1]
grd_ingested_file = r"C:/Data_001/Poland_Defense/outputs/20250902.pix"
land_mask= r"C:\Data_001\Poland_Defense\Landsat\land_mask.pix"

print ("Processing............")
print ("Input GRD File:", grd_raw_file)
print ("Ingested file path:", grd_ingested_file)
print ("Land Mask:", land_mask)

# SARINGEST Import
# dbiw = []
dbiw = [9000,1800,5000,5000]
poption = 'NEAR'
dblayout = 'BAND'
calibtyp = 'NONE'
saringest(grd_raw_file, grd_ingested_file, dbiw, poption, dblayout, calibtyp)

# ORTHO
mfile = grd_ingested_file
dbic = []
mmseg = [4]
dbiw = []
srcbgd = ""
ortho_export = r"C:/Data_001/Poland_Defense/outputs/o20250902.pix"
ftype = "PIX"
foptions = ""
outbgd = []
ulx = ""
uly = ""
lrx = ""
lry = ""
edgeclip = []
tipostrn = ""
mapunits = ""
bxpxsz = ""
bypxsz = ""
filedem = r"C:\Data_001\Poland_Defense\DEM\DEM_COP30.tif"
dbec = []
backelev = []
elevref = ""
elevunit = ""
elfactor = []
proc = ""
sampling = []
resample = ""

ortho( mfile, dbic, mmseg, dbiw, srcbgd, ortho_export, ftype, foptions, outbgd,
ulx, uly, lrx, lry, edgeclip, tipostrn, mapunits, bxpxsz, bypxsz,
filedem, dbec, backelev, elevref, elevunit, elfactor, proc, sampling,
resample )

# Create image channel
file		=	ortho_export
pciop		=	'ADD'
pcival		=	[0,0,2,0,0,0]

pcimod( file,pciop,pcival )

# Apply Lee Filter
file	=	ortho_export
dbic	=	[1]	# channel to be filtered
dboc	=	[3]	# filtered results
flsz	=	[7]	# specifies a 7x7 filter
noise	=	'BOTH'	# multiplicative noise
noisevar	=	[]	# noise variance
nlook	=	[]	# number of looks; defaults to 1.0
addmean	=	[]	# ignore additive mean
mulmean	=	[]	# defaulted to 1.0.
thrvar	=	[]	# ignore variance threshold
mask	=	[]	# process only this subset
imagefmt	=	''	# amplitude image format

fle( file, dbic, dboc, flsz, noise,noisevar, 
     nlook,addmean,mulmean,thrvar,mask, imagefmt )


# build pyramids
file	=	ortho_export
dboc	=	[]	# build an image pyramid for each image in the file
force	=	""	# default, no forced replacement of existing levels
olevels	=	[]	# default overview levels (2, 4, 8)
poption	=	"AVER"	# average resampling

# get land mask
fili     = land_mask       # input polygon file
dbvs     = [2]               # polygon layer
filo     = ortho_export    # output file to be created
dbsd     = ''                # use default, "Bitmap polygons gridded from vector"
pixres   = []           # make 10 meter square pixels
ftype    = ""             # output format type
foptions = ""                # output options

poly2bit( fili, dbvs, filo, dbsd, pixres, ftype, foptions )

# burnmask into raster
fili = ortho_export         # input raster
dbic = [3]                # default, process all channels
mask = [2]               # use first segment as the mask
maskfile = ''  # mask file
burnval = [32768]            # set masked pixels to 0
inclus = "yes"           # inclusive mask
filo = ortho_export       # output file to be created
dboc =  [4]               # default, creating output file
ftype = ''               # default, use PIX
foptions = ''            # default, no options

burnmask( fili, dbic, mask, maskfile, burnval, inclus, filo, dboc, ftype, foptions )

# extract ships through EXPOLRAS
FILI	=	ortho_export
DBIC	=	[4]
THRTYPE	=	"PixelValue"
TVAL	=	[150]
AREAVAL	=	[5.0]	# only features larger than X pixels are retained
COMPVAL	=	[]
FILO	=	ortho_export
FTYPE	=	""
FOPTIONS	=	""

expolras( FILI, DBIC, THRTYPE, TVAL, AREAVAL, COMPVAL, FILO, FTYPE, FOPTIONS )

# make a centroid with the ship detection locations
fili          =  ortho_export
filo          =  ortho_export
dbvs          = [3] 	# Uses DBIC
dbic          =  []	# Uses channel 2
srcattr       = "" 	# Default is "COPY"
centroid  = "" 	# Default is "Polygons"

crcentroid( fili, filo, dbvs, dbic, srcattr, centroid )

#remove unwanted channels
file		=	ortho_export
pciop		=	'DEL'
pcival		=	[1,2,3]
pcimod( file,pciop,pcival )

end = time.time()
elapsed = end - start
print(f"Elapsed time: {elapsed:.2f} seconds")