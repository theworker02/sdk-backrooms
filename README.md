# SDK Backrooms

**Magnexis** · A field guide to software you once needed a very specific device to write.

[Browse all 100 entries](CATALOG.md) · [Try the four reconstructions](lab/README.md) · [Searchable JSON](catalog.json) · [Research notes](RESEARCH.md)

In 2003 you could write applications for a wristwatch, steer a miniature car from a phone, or simulate a multimedia message arriving on a Nokia. Two years later, you could send an XML menu to an office telephone.

Here’s what one of those menus looks like in our [offline preview](lab/phone.py). The menu is original. The element names come from the phone API.

```text
+------------------------+
|BACKROOMS / NIGHT SHIFT |
|  Listen to hold music  |
|> Lost and found        |
|  Page the archivist    |
+------------------------+
```

## Pick a shelf

Shelf | Start here
---|---
[Objects with screens](CATALOG.md#objects-with-screens) | The Timex watch ran assembly-language WristApps. Fossil put Palm OS on a 160 × 160 display.
[Phones before the app store](CATALOG.md#phones-before-the-app-store) | Follow Nokia from GEOS to Symbian, or examine what was left of the Sidekick after its data service closed.
[Sound, motion and unusual input](CATALOG.md#sound-motion-and-unusual-input) | Compare force feedback, pen strokes, animated desktop assistants and RealJukebox visualizers.
[Desktop and graphics](CATALOG.md#desktop-and-graphics) | Start with a 1987 OS/2 kit and end up in a Netscape 8 theme.
[Lost services and browser tools](CATALOG.md#lost-services-and-browser-tools) | Try a GitHub v2 response or investigate how Gears made web applications work offline.
[Later SDK retirements](CATALOG.md#later-sdk-retirements) | Trace a retired client to its maintainer’s notice before planning a migration.

**What counts as lost?** A discontinued service, an unsupported SDK and an old edition of a living platform are different cases. We include all three. An archive listing alone establishes only that someone cataloged an artifact. The dates beside those records come from contributors.

## Explore locally

Everything can be read on GitHub. For local search and experiments, use Python 3.11+ with SQLite. No dependencies to install, account, web server or deployment required. The optional live GitHub example uses the GitHub CLI.

```sh
git clone https://github.com/theworker02/sdk-backrooms.git
cd sdk-backrooms
python shelves.py Nokia
python shelves.py --level Port
python lab/phone.py --select 2
python lab/car.py "#1131131"
python lab/rms.py
python -m unittest -v
```

Use `py` on Windows or `python3` on macOS and Linux if needed. Development checks were run on Windows with Python 3.13.

## Bring back one small thing

Of the first 100 entries, **4** have working experiments, **15** suggest bounded ports, **46** propose simulations and **35** need more research. [Read how to contribute](RESEARCH.md#adding-an-entry) or [suggest a find](https://github.com/theworker02/sdk-backrooms/issues/new) with a public manual and one behavior you want to see again.

This repository contains original notes and code. No vintage installers, firmware, ROMs, keys or vendor source are included. External holdings are unverified. You can try every reconstruction without running archived software.
