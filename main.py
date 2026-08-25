import numpy as np
from plotting import plot_signals

SAMPLE_RATE = 10000
CARRIER_FREQUENCY = 1000
SAMPLES_PER_SYMBOL = 20
NUM_SUBCARRIERS = 8

def bpsk_modulate(bits):
    return 2 * bits - 1

def qpsk_modulate(bits):
    bits = bits.reshape(-1, 2)

    i = 2 * bits[:, 0] - 1
    q = 2 * bits[:, 1] - 1

    return (i + 1j * q) / np.sqrt(2)

def qam16_modulate(bits):
    bits = bits.reshape(-1, 4)

    levels = np.array([-3, -1, 3, 1])

    i = levels[2 * bits[:, 0] + bits[:, 1]]
    q = levels[2 * bits[:, 2] + bits[:, 3]]

    return (i + 1j * q) / np.sqrt(10)

def ofdm_modulate(bits):
    symbols = qpsk_modulate(bits)

    symbols = symbols[
        :len(symbols) // NUM_SUBCARRIERS
        * NUM_SUBCARRIERS
    ]

    symbols = symbols.reshape(
        -1,
        NUM_SUBCARRIERS
    )

    return np.fft.ifft(
        symbols,
        axis=1
    ).flatten()

def make_waveform(baseband):
    baseband = np.repeat(
        baseband,
        SAMPLES_PER_SYMBOL
    )

    t = np.arange(len(baseband)) / SAMPLE_RATE

    carrier = np.cos(
        2 * np.pi * CARRIER_FREQUENCY * t
    )

    rf = baseband.real * carrier

    return baseband, carrier, rf

modulation = input(
    "Choose modulation (BPSK, QPSK, 16QAM, OFDM): "
).upper()

bits_input = input('Input bits (Type "random" if you\'re lazy): ')

if bits_input.lower() == "random":
    bits_input = "".join(
        np.random.choice(["0", "1"], 32)
    )

if not all(bit in "01" for bit in bits_input):
    raise ValueError("Bits must contain only 0 and 1")

bits = np.array([
    int(bit)
    for bit in bits_input
])


if modulation == "BPSK":

    symbols = bpsk_modulate(bits)

elif modulation == "QPSK":

    if len(bits) % 2 != 0:
        raise ValueError(
            "QPSK requires a multiple of 2 bits"
        )

    symbols = qpsk_modulate(bits)

elif modulation == "16QAM":

    if len(bits) % 4 != 0:
        raise ValueError(
            "16QAM requires a multiple of 4 bits"
        )

    symbols = qam16_modulate(bits)

elif modulation == "OFDM":

    if len(bits) % (2 * NUM_SUBCARRIERS) != 0:
        raise ValueError(
            f"OFDM requires a multiple of "
            f"{2 * NUM_SUBCARRIERS} bits"
        )

    symbols = ofdm_modulate(bits)

else:
    raise ValueError(
        "Choose BPSK, QPSK, 16QAM, or OFDM"
    )

baseband, carrier, rf = make_waveform(symbols)

print("\nInput bits:")
print(bits)

print("\nBaseband symbols:")
print(symbols)

plot_signals(
    bits,
    baseband,
    carrier,
    rf,
    SAMPLE_RATE,
    modulation
)