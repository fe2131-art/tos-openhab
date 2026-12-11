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

## Privacy policy

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network. Privacy policy URL: https://github.com/fe2131-art/tos-openhab#privacy-policy

## Third-party API disclosure

Third-party API disclosure: this packaging adds no third-party API calls, analytics or telemetry of its own. Any external connections are made by the upstream application itself as part of its own features (such as integrations, notifications or update checks that the user configures or enables), sending only the data needed for those features to the destinations involved; see the upstream documentation linked above for details.
