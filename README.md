# openHAB for TOS 7 (TerraMaster App Center package)

A TOS 7 **Docker application package** for
[openHAB](https://www.openhab.org/) — an open-source,
technology-agnostic home automation platform: connect devices and
services from different manufacturers through add-ons and build
automations in the web interface — for TerraMaster NAS devices
running TOS 7.0+.

Single container. Packaged from the official openHAB Docker image
on Docker Hub, `openhab/openhab:5.2.5` (package version is 5.2.5).

## License

openHAB is licensed under the **Eclipse Public License 2.0** (see
`upstream-LICENSE.txt`, byte-identical in the openhab-core and
openhab-docker repositories). No enterprise/premium carve-out.

## First run

openHAB has **no default password and no pre-created account**. On
first start, open the web interface and create the administrator
account in the setup wizard — do this before anyone else can reach
the port, because until the first administrator exists, whoever
reaches the port first can create it. All data (configuration,
user data and add-ons) is stored in the TOS data folder — back it
up with the rest of the NAS data.

Only the web interface port is published. Add-ons that need their
own ports, multicast/broadcast discovery (UPnP) or host networking
are not pre-wired. First start initializes the empty data folders,
so allow a few minutes before the web interface answers.

## Package contents

The submitted package (`openhab-fe2131art.tar.gz`, attached to
this repository's Releases) follows the TOS 7 Application
Development Guide, Chapter 9 (Docker Development) and contains
exactly four files:

| File | Description |
|---|---|
| `config.ini` | Application metadata (JSON) |
| `openhab-fe2131art.lang` | Multilingual listing text (26 languages) |
| `openhab-fe2131art.svg` | Application icon (original artwork, drawn for this package) |
| `docker-compose.yml` | Container orchestration (Compose Spec 3.8) |

The package runs the **official upstream Docker image**
`openhab/openhab:5.2.5`
(multi-architecture: `linux/amd64` + `linux/arm64`), pinned to a
fixed tag. Only the web interface port is published
(18122 → 8080). The compose repeats the image's own healthcheck
probe.

## Rebuilding

`build_packages.py` rebuilds the submitted package deterministically
from `src/openhab/` — rebuilding the same sources reproduces the
same sha256 for both archives:

```sh
python3 build_packages.py
```

Submitted digests:

- x86_64: `ae556adbd5923334d41fd03f4d2c0c2de033d80dec6a18b2060464e491861a4a`
- aarch64: `1ed20dd0bfcfb33bed88f97aeb347f67af295d37a6e196298eba0184f7db6fc0`
