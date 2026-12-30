Written remotely for a colleague based on the other libraries for BlueROV2 Navigator. Beware that is was not tested by me on the hardware, all I can attest to is that the ROV still works after running `power.py` with the Power Sense Module (PSM).

[PSM Store Link](https://bluerobotics.com/store/comm-control-power/control/psm-asm-r2-rp/) contains these important details:
1. Max Voltage Input: 25.2 V (6S)
2. Max Current Sensing: 100 A (non-continuous)
3. Voltage Sense Output: 11.0 V/V
4. Current Sense Output: 37.8788 A/V (offset by 0.330 V)

[PSM Schematic](docs/PSM-ELEC-PCB-R2.pdf)
