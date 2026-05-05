import numpy as np
import matplotlib.pyplot as plt
from scipy.io.wavfile import write

def generate_signal(frequency, duration, sample_rate):
    time = np.arange(0, duration, 1/sample_rate)
    signal = np.sin(2 * np.pi * frequency * time)
    return signal

def generate_noise(amplitude, duration, sample_rate):
    time = np.arange(0, duration, 1/sample_rate)
    noise = amplitude * np.random.randn(len(time))
    return noise

def generate_audio_signal(frequency, amplitude, duration, sample_rate):
    signal = generate_signal(frequency, duration, sample_rate)
    noise = generate_noise(amplitude, duration, sample_rate)
    audio_signal = signal + noise
    return audio_signal

frequency = 440
amplitude = 0.5
duration = 1
sample_rate = 44100

audio_signal = generate_audio_signal(frequency, amplitude, duration, sample_rate)

plt.plot(audio_signal)
plt.show()

write("audio_signal.wav", sample_rate, audio_signal)

def generate_sine-wave(frequency, duration, sample_rate):
    time = np.arange(0, duration, 1/sample_rate)
    signal = np.sin(2 * np.pi * frequency * time)
    return signal

def generate_square_wave(frequency, duration, sample_rate):
    time = np.arange(0, duration, 1/sample_rate)
    signal = np.sign(np.sin(2 * np.pi * frequency * time))
    return signal

sine_wave = generate_sine_wave(440, 1, 44100)
square_wave = generate_square_wave(440, 1, 44100)

plt.plot(sine_wave)
plt.show()

plt.plot(square_wave)
plt.show()

write("sine_wave.wav", 44100, sine_wave)
write("square_wave.wav", 44100, square_wave)

def generate_triangle_wave(frequency, duration, sample_rate):
    time = np.arange(0, duration, 1/sample_rate)
    signal = 2 * np.abs(2 * (time * frequency - np.floor(0.5 + time * frequency))) - 1
    return signal

triangle_wave = generate_triangle_wave(440, 1, 44100)

plt.plot(triangle_wave)
plt.show()

write("triangle_wave.wav", 44100, triangle_wave)

def generate_sawtooth_wave(frequency, duration, sample_rate):
    time = np.arange(0, duration, 1/sample_rate)
    signal = 2 * (time * frequency - np.floor(0.5 + time * frequency))
    return signal

sawtooth_wave = generate_sawtooth_wave(440, 1, 44100)

plt.plot(sawtooth_wave)
plt.show()

write("sawtooth_wave.wav", 44100, sawtooth_wave)