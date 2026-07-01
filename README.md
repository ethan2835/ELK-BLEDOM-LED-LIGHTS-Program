# ELK-BLEDOM-LED-LIGHTS-Program
A Python-based BLE controller for ELK-BLEDOM LED strips. Features an asynchronous I/O interface using Bleak to manage device connectivity, color transitions, and brightness levels. Designed for local hardware orchestration and integration into custom smart-home pipelines.

Python Script to control ELK-BLEDOM LED light strips via Bluetooth Low Energy.

## Features
- Async connection handling with `bleak`.
- Power on/off control.
- Custom brightness adjustments (0-255).
- Custom RGB color selection.

## Requirements
- `bleak` library: `pip install bleak`

## Usage
Run the script using:
`python ELK_BLEDOM_Lights.py`
