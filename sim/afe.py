
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

sensitivity = 0.040
bias = 1.65
acceleration = 2
gain = 10

sensor_variation = sensitivity * acceleration
sensor_min = bias - sensor_variation
sensor_max = bias + sensor_variation

output_min = bias - sensor_variation * gain
output_max = bias + sensor_variation * gain

adc_bits = 12
adc_voltage = 3.3
adc_levels = 2 ** adc_bits
adc_lsb = adc_voltage / adc_levels
acceleration_resolution = adc_lsb / (gain * sensitivity)

R = 21.5e3
C1 = 22e-9
C2 = 10e-9

f0 = 1 / (2 * np.pi * R * np.sqrt(C1 * C2))
Q = 0.5 * np.sqrt(C1 / C2)

numerator = [1]
denominator = [R**2 * C1 * C2, 2 * R * C2, 1]

system = signal.TransferFunction(numerator, denominator)

frequencies = np.logspace(0, 4, 1000)
w = 2 * np.pi * frequencies

w, response = signal.freqresp(system, w=w)
magnitude = 20 * np.log10(np.abs(response))

cutoff_index = np.argmin(np.abs(magnitude + 3.0103))
cutoff_frequency = frequencies[cutoff_index]

print("VIBEGUARD AFE CALCULATIONS")
print("--------------------------")
print(f"Sensor voltage: {sensor_min:.3f} V to {sensor_max:.3f} V")
print(f"Amplifier output: {output_min:.3f} V to {output_max:.3f} V")
print(f"ADC resolution: {adc_lsb * 1000:.3f} mV/LSB")
print(f"Acceleration resolution: {acceleration_resolution * 1000:.3f} mg/LSB")
print(f"Natural frequency: {f0:.2f} Hz")
print(f"Quality factor: {Q:.3f}")
print(f"Simulated -3 dB frequency: {cutoff_frequency:.2f} Hz")

plt.figure(figsize=(10, 6))
plt.semilogx(frequencies, magnitude)
plt.axhline(-3.0103, linestyle="--", label="-3 dB")
plt.axvline(cutoff_frequency, linestyle="--", label="Cutoff frequency")
plt.title("VibeGuard AFE Low-Pass Filter Response")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude (dB)")
plt.grid(True, which="both")
plt.legend()
plt.tight_layout()
plt.savefig("docs/afe_bode.png", dpi=300)
plt.show()
