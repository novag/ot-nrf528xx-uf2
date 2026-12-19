[![Build][ot-gh-action-build-svg]][ot-gh-action-build]

[ot-gh-action-build]: https://github.com/openthread/ot-nrf528xx/actions?query=workflow%3ABuild+branch%3Amain+event%3Apush
[ot-gh-action-build-svg]: https://github.com/openthread/ot-nrf528xx/workflows/Build/badge.svg?branch=main&event=push

---

# This fork: nRF52840 boards with a UF2 bootloader

Two small patches to build the OpenThread RCP for nRF52840 boards that ship with the Adafruit nRF52 UF2 bootloader, such as the nice!nano and its clones ("nRF52840 Super Mini", "ProMicro nRF52840"). The result is a Thread radio for an OpenThread Border Router, over USB.

- **`-DOT_BOOTLOADER=UF2_S140`** links the image at `0x26000`, behind the MBR and SoftDevice S140 6.1.1 that the bootloader keeps in flash. Check `INFO_UF2.TXT` on the bootloader drive: with S140 7.x, the application starts at `0x27000` and this layout does not fit.
- **USB start.** Upstream starts USB on a power event that fires only when VBUS appears. After a reset with the cable connected (after flashing, or the reset button), no event comes and the board does not show up until it is unplugged and plugged in again. The transport now checks VBUS at start.

`script/bin2uf2.py` wraps the binary in UF2 blocks (family `0xADA52840`).

Build:

```bash
OT_CMAKE_BUILD_DIR=build-uf2 OT_CMAKE_NINJA_TARGET=ot-rcp ./script/build nrf52840 USB_trans -DOT_BOOTLOADER=UF2_S140
arm-none-eabi-objcopy -O binary build-uf2/bin/ot-rcp build-uf2/bin/ot-rcp.bin
python3 script/bin2uf2.py build-uf2/bin/ot-rcp.bin 0x26000 build-uf2/bin/ot-rcp.uf2
```

Flash:

1. Press reset twice, quickly (within half a second). The bootloader shows up as a USB drive, `NICENANO` on a nice!nano clone.
2. Keep a copy of its `CURRENT.UF2`: that is the image the board came with.
3. Copy `ot-rcp.uf2` to the drive.

The board restarts as *nRF528xx OpenThread Device* (USB `1915:cafe`). As upstream, the RCP reads and sends only while the host holds DTR on.

Tested on one nice!nano clone (bootloader 0.10.0, SoftDevice S140 6.1.1, with a 32 kHz crystal): Spinel answers and energy scans work, after flashing, after a reset and after plugging in.

---

# OpenThread on Nordic NRF528xx Example

This repo contains example platform drivers for [Nordic Semiconductor nRF52840 SoC][nrf52840], [Nordic Semiconductor nRF52833 SoC][nrf52833] and [Nordic Semiconductor nRF52811 SoC][nrf52811].

[nrf52840]: https://www.nordicsemi.com/Products/Low-power-short-range-wireless/nRF52840
[nrf52833]: https://www.nordicsemi.com/Products/Low-power-short-range-wireless/nRF52833
[nrf52811]: https://www.nordicsemi.com/Products/Low-power-short-range-wireless/nRF52811

To learn more about building and running the examples please check:

- [OpenThread on nRF52840 examples][nrf52840-page]
- [OpenThread on nRF52833 examples][nrf52833-page]
- [OpenThread on nRF52811 examples][nrf52811-page]

[nrf52840-page]: src/nrf52840/README.md
[nrf52833-page]: src/nrf52833/README.md
[nrf52811-page]: src/nrf52811/README.md

# Contributing

We would love for you to contribute to OpenThread and help make it even better than it is today! See our [Contributing Guidelines](https://github.com/openthread/openthread/blob/main/CONTRIBUTING.md) for more information.

Contributors are required to abide by our [Code of Conduct](https://github.com/openthread/openthread/blob/main/CODE_OF_CONDUCT.md) and [Coding Conventions and Style Guide](https://github.com/openthread/openthread/blob/main/STYLE_GUIDE.md).

# License

OpenThread is released under the [BSD 3-Clause license](https://github.com/openthread/ot-nrf528xx/blob/main/LICENSE). See the [`LICENSE`](https://github.com/openthread/ot-nrf528xx/blob/main/LICENSE) file for more information.

Please only use the OpenThread name and marks when accurately referencing this software distribution. Do not use the marks in a way that suggests you are endorsed by or otherwise affiliated with Nest, Google, or The Thread Group.

# Need help?

OpenThread support is available on GitHub:

- Bugs and feature requests pertaining to the Nordic NRF528xx example — [submit to the openthread/ot-nrf528xx Issue Tracker](https://github.com/openthread/ot-nrf528xx/issues)
- OpenThread bugs and feature requests — [submit to the OpenThread Issue Tracker](https://github.com/openthread/openthread/issues)
- Community Discussion - [ask questions, share ideas, and engage with other community members](https://github.com/openthread/openthread/discussions)
