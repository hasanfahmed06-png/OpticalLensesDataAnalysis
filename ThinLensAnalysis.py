import pandas
import matplotlib.pyplot as plt
import numpy as np

datafile = pandas.read_excel('PHYS 2007 Thin Lens-3.xlsx')

xdata = np.array(datafile['1/s0'].to_numpy())
ydata = np.array(datafile['1/si'].to_numpy())
x_err = np.array(datafile['sigma 1/s0'].to_numpy())
y_err = np.array(datafile['sigma 1/si'].to_numpy())

fig, ax = plt.subplots()

ax.errorbar(xdata, ydata, yerr=y_err, xerr=x_err, fmt='.', ecolor='red', elinewidth=2, capsize=5, label='Inverse image to Lens Distance')

ax.set_xlabel("Inverse distance from lens to object (1/cm)")
ax.set_ylabel("Inverse distance from lens to image (1/cm)")
plt.title("Inverse object distance vs inverse image distance")

plt.grid(True)

FitParameters, CovMatrix = np.polyfit(xdata, ydata, 1, cov = True)
FitParametersErr = np.sqrt(np.diag(CovMatrix))
slope, yInt = FitParameters

print("FitParameters: ", FitParameters)
print("CovMatrix: ", CovMatrix)
print("FitParametersErr: ", FitParametersErr)
print("slope: ", slope)
print("yInt: ", yInt)

x_fit = np.linspace(min(xdata), max(xdata), 100)
y_fit = slope * x_fit + yInt
ax.plot(x_fit, y_fit, 'b-', label=f'Best Fit: y = {slope:.2f}x + {yInt:.2f}')
ax.legend()
ThinLensFocal = 1 / yInt
print("ThinLensFocal: ", ThinLensFocal)
ThinLensFocalErr = (FitParametersErr[1])/(yInt ** 2)
print("ThinLensFocalErr: ", ThinLensFocalErr)

y = slope * xdata + yInt

chi_squared = sum(((ydata - y) / y_err) ** 2)

dof = len(xdata) - 2

chi_squared_reduced = chi_squared / dof


print(f"Chi-squared: {chi_squared:.3f}")
print(f"Reduced Chi-squared: {chi_squared_reduced:.3f}")
