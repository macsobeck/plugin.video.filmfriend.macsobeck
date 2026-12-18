# Filmfriend Kodi Add-on – Kodi 21 Omega & LibreELEC

English | [Deutsch](README.de.md)

**[Filmfriend Kodi Add-on project website](https://macsobeck.github.io/plugin.video.filmfriend.macsobeck/)**

> **What’s new in 1.4.6**
>
> - **Browse the full movie catalogue.** Use **Next page** to see titles beyond
>   the first 500.
> - **Updated Kodi installer.** The ZIP includes new artwork and the full GPL
>   license. Widevine playback requires InputStream Adaptive 21.5.0 or newer.
> - **Separate sign-ins.** Upgrading this fork keeps your current session.
>   If you’re switching from the former add-on, sign in once in this fork.
>
> See the [changelog](changelog.txt) for details.

Use **Filmfriend on Kodi** to watch films and series from participating public
libraries. This independent Filmfriend Kodi add-on is maintained by macsobeck
for Kodi 21 Omega and LibreELEC, with Widevine playback and current
authentication support, including changes affecting Stuttgart Public Library.

[Download the latest Filmfriend release](https://github.com/macsobeck/plugin.video.filmfriend.macsobeck/releases/latest)
· [Installation guide](https://macsobeck.github.io/plugin.video.filmfriend.macsobeck/)

> This is an independent community project and is not affiliated with
> Filmfriend. A valid account at a participating public library is required.

## Features and compatibility

- Watch Filmfriend films and series directly in Kodi
- Supports Kodi 21 Omega, LibreELEC, and Python 3
- Widevine playback through InputStream Adaptive 21.5.0 or newer
- English and German user interface
- Participating libraries in Germany, Austria, Switzerland, Liechtenstein,
  Belgium, Luxembourg, and France
- Promptly maintained authentication support, particularly for Stuttgart
  Public Library

## Install the Filmfriend Kodi add-on

1. Download the current Kodi installation file from
   [GitHub Releases](https://github.com/macsobeck/plugin.video.filmfriend.macsobeck/releases/latest).
2. In Kodi, open **Add-ons → Install from zip file** and select the downloaded
   file.
3. Make sure Widevine CDM is configured, for example through the settings of
   the **InputStream Helper** add-on.
4. Open this add-on's settings and select **Login**.
5. Choose your country and library, then sign in with your valid library
   account.

This fork uses the separate add-on ID `plugin.video.filmfriend.macsobeck`.
Repositories containing `plugin.video.filmfriend.de` therefore cannot replace
or update it.

## Move from another Filmfriend add-on

You can keep `plugin.video.filmfriend.de` installed while you try this fork.
Use **Login** in this add-on’s settings to sign in separately. It does not read
the other add-on’s settings or tokens. An update of this fork keeps its own
existing sign-in. Verify playback before removing the former add-on.

## Login and playback help

- **“Login has expired”:** Install the latest version, then sign in again from
  the add-on settings.
- **Video does not start:** Check that InputStream Adaptive and Widevine CDM
  are configured.
- **Library is missing or login fails:** Open a
  [GitHub issue](https://github.com/macsobeck/plugin.video.filmfriend.macsobeck/issues)
  and include your Kodi version, operating system, and library. Never publish
  passwords or tokens.

## History and licensing

This is an independent maintenance fork of Ingo-FP-Angel's
`plugin.video.filmfriend.de`. It was created so that authentication changes
required by Stuttgart Public Library can be handled promptly. Historical
attribution does not imply active ownership or an update relationship.

The add-on is licensed under GPL-2.0-only. See `LICENSE-NOTICE.md` for a
plain-language summary and `LICENSE.txt` for the controlling license text.

## Development assistance

This repository was developed and is maintained by macsobeck with assistance
from OpenAI Codex for code analysis, implementation, testing, documentation,
and release preparation. All changes are reviewed and published by the
repository maintainer.

## Development

Architecture, authentication and token lifecycle, Filmfriend endpoints,
Widevine playback, migration behavior, and Kodi 21/LibreELEC risks are
documented in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

Run the tests without Kodi:

```sh
python3 -m unittest discover -s tests -v
```

For packaging and on-device verification, see the [Kodi validation checklist](docs/ARCHITECTURE.md#kodi-release-checks).
