from netCDF4 import Dataset
import sys
import numpy as np
from scipy.stats import skew
from scipy.stats import norm 
import os.path

import matplotlib.mlab as mlab
import matplotlib.pyplot as plt

import pylab


if len(sys.argv) != 3:
        print (" ")
        print ('Usage: ' + sys.argv[0] + ' <filename1.nc>  <filename2.nc>')
        print (" ")
        sys.exit(1)

if os.path.exists(sys.argv[1]):
        print ('Found ' + sys.argv[1])
else:
        print (" ")
        print ('File does not exist: ' + sys.argv[1])
        print (" ")
        sys.exit(2)

if os.path.exists(sys.argv[2]):
        print ('Found ' + sys.argv[2])
else:
        print (" ")
        print ('File does not exist: ' + sys.argv[2])
        print (" ")
        sys.exit(3)


o = Dataset(sys.argv[1])
p = Dataset(sys.argv[2])

importantVars = [ 'U', 'V', 'W', 'T', 'PH', 'QVAPOR', 'TSLB', 'MU', 'TSK', 'RAINNC' ]


print("")
print("")
print("")
print ("Differences of the output from two WRF model simulations for a few important fields")
print ("Variable Name                Minimum      Maximum      Average      Std Dev        Skew")
print ("=========================================================================================")
for v in importantVars:
    diffs = p.variables[v][:] - o.variables[v][:]
    print ('{0:24s} {1:12g} {2:12g} {3:12g} {4:12g} {5:12g}'.format(v, np.min(diffs[:]),np.max(diffs[:]),np.mean(diffs[:]),np.std(diffs[:]),skew(diffs[:],axis=None)))


print("")
print("")
print("")

ny = 1701
nx = 1900
def pattern_cor(a, b):
    return np.corrcoef(a.flatten(), b.flatten())[0, 1]

print ("Correlations of the output from two WRF model simulations for a few important fields")
print ("Variable Name                Correlation            RMSE")
print ("========================================================")

for v in importantVars:
    varo = o.variables[v][:]
    varp = p.variables[v][:]

    diff = (varo - varp) ** 2
    rmse = np.sqrt(np.sum(diff) / (ny * nx))
    rc = pattern_cor(varo, varp)

    print ('{0:24s} {1:12g} {2:18g}'.format(v, rc, rmse ))

