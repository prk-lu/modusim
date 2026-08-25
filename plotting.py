import matplotlib
matplotlib.use("TkAgg")

import numpy as np
import matplotlib.pyplot as plt

def plot_signals(
    bits,
    baseband,
    carrier,
    rf_signal,
    sample_rate,
    modulation
):

    t = np.arange(len(baseband)) / sample_rate

    fig, axes = plt.subplots(
        4,
        1,
        figsize=(12, 9)
    )

    axes[0].step(
        np.arange(len(bits)),
        bits,
        where="post"
    )

    axes[0].set_title("Input Bits")
    axes[0].set_xlabel("Bit")
    axes[0].set_ylabel("Value")
    axes[0].set_ylim(-0.2, 1.2)
    axes[0].grid()

    axes[1].plot(
        t,
        baseband.real
    )

    axes[1].set_title(
        f"{modulation} Baseband"
    )

    axes[1].set_xlabel("Time (s)")
    axes[1].set_ylabel("Amplitude")
    axes[1].grid()

    axes[2].plot(
        t,
        carrier
    )

    axes[2].set_title("Carrier")
    axes[2].set_xlabel("Time (s)")
    axes[2].set_ylabel("Amplitude")
    axes[2].grid()

    axes[3].plot(
        t,
        rf_signal
    )

    axes[3].set_title(
        f"Transmitted {modulation} Waveform"
    )

    axes[3].set_xlabel("Time (s)")
    axes[3].set_ylabel("Amplitude")
    axes[3].grid()

    plt.tight_layout()
    plt.savefig("modulation.png", dpi=300, bbox_inches="tight")
    plt.show()