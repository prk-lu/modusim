# ModuSim

Python project that visualizes how digital data is converted from bits into modulated waveforms and back.

## Motivation

I wanted a simple way to see what is actually happening to a signal during digital modulation. Instead of only working with equations or diagrams, ModuSim lets you enter your own bits and watch them turn into a baseband signal, interact with a carrier, and become a transmitted waveform.

## Features

- BPSK modulation
- QPSK modulation
- 16-QAM modulation
- OFDM
- Custom or randomly generated bit sequences
- Visualizes baseband, carrier, and transmitted waveforms

## Example (BPSK)

![BPSK example](example/bpsk.png)

## How It Works

- The program takes a binary sequence such as `1001011010100101`.
- The bits are mapped into symbols depending on the selected modulation.
- The symbols form a baseband signal.
- The baseband signal is combined with a carrier to produce the transmitted waveform.
- The resulting waveform is visualized to show how the original bits affect the signal.

## Requirements

- Python
- NumPy
- Matplotlib

## Resources

- [Wireless Communication Systems Playlist](https://www.youtube.com/watch?v=wPdeF2EnwuM&list=PLTd6ceoshprdYxPhsPcR6yWLMeqsU3t9M)  
  A helpful introduction to digital communications and wireless systems. I used it as a reference while building ModuSim.
