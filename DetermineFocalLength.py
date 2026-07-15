import pandas
import matplotlib
import numpy as np

datafile = pandas.read_excel('PHYS2007Infinity.xlsx')

FocalLength = np.array(datafile['S'].to_numpy())

AverageFocalLength = np.mean(FocalLength)
FocalLengthStd = np.std(FocalLength)
AverageFocalLengthErr = FocalLengthStd / (len(FocalLength) ** 0.5)

print(AverageFocalLength)
print(AverageFocalLengthErr)
