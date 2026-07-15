import pandas
import matplotlib.pyplot as plt
import numpy as np

datafile = pandas.read_excel('MagnificationData.xlsx')

xdata = np.array(datafile['S (distance to object cm)'].to_numpy())
ydata = np.array(datafile['1/M'].to_numpy())
x_err = np.array(datafile['err on S (cm)'].to_numpy())
y_err = np.array(datafile['Sigma 1/M'].to_numpy())

fig, ax = plt.subplots()

ax.errorbar(xdata, ydata, yerr=y_err, xerr=x_err, fmt='.', ecolor='red', elinewidth=2, capsize=5, label='Inverse Magnification with error bars')

ax.set_xlabel("Distance from center of lens to object (cm)")
ax.set_ylabel("Inverse of magnification ratio (ho/h)")
plt.title("Distance from center of lens to object vs. Inverse of magnification ratio")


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
plt.grid(True)

MagnificationFocal = -1 / slope
print("MagnificationFocal: ", MagnificationFocal)
MagnificationFocalErr = (FitParametersErr[0])/(slope ** 2)
print("MagnificationFocalErr: ", MagnificationFocalErr)

y = slope * xdata + yInt

chi_squared = sum(((ydata - y) / y_err) ** 2)

dof = len(xdata) - 2

chi_squared_reduced = chi_squared / dof


print(f"Chi-squared: {chi_squared:.3f}")
print(f"Reduced Chi-squared: {chi_squared_reduced:.3f}")
