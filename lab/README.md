# Reconstruction bench

[Entrance](../README.md) · [Catalog](../CATALOG.md)

Run these commands from the repository root. These are independent Python implementations of small behaviors. None loads a vendor SDK.

## The car you could drive from a keypad

```sh
python lab/car.py "#1131131"
```

The [2003 review](https://www.geekzone.co.nz/content.asp?contentid=1741) describes 1 for forward, 4 for reverse, 2 for left and 3 for right. The [archived item](https://archive.org/details/bluetooth-car) is an SDK example application. Our replay starts north at S. Try replacing # with * and compare the distance to the final arrow.

The three speed keys *, 0 and # select one, two and three cells respectively in this model. Distances, speed order, instantaneous right-angle turns and the absence of inertia are modeling choices. There is no Bluetooth traffic or emulation of the original Java binary.

## A menu for the office phone

```sh
python lab/phone.py lab/menu.xml --select 2
```

The [2005 archive record](https://archive.org/details/aastra_pa-001004-00-00-xml-api-guide) provides the historical context. The syntax follows a [later Mitel guide, page 49](https://www.mitel.com/sites/default/files/s3_imports/Devices%20and%20Accessories/IP%20Phones/6900%20Series/6900%20SIP%20Phones/5.0/en/58015045-00-XML-API.pdf#page=49). Exact 2005 firmware compatibility is unverified.

Edit [menu.xml](menu.xml) to create a new menu. Supply UTF-8 without declarations, ASCII labels, a title and one or more prompt/URI pairs. The preview clips rows to an illustrative 24 columns. Selection is one-based. URI text is required but never opened. Attributes are ignored. Icons, softkeys and navigation are outside the subset. Input is limited to 16 KiB.

## A save slot for a Java phone

```sh
python lab/rms.py
```

The [MIDP RecordStore contract](https://docs.oracle.com/javame/config/cldc/ref-impl/midp2.0/jsr118/javax/microedition/rms/RecordStore.html) assigns IDs starting at one. Delete the highest record and insert another. Its ID still advances. SQLite AUTOINCREMENT preserves that distinction across reopens.

```python
from contextlib import closing
from pathlib import Path
from lab.rms import RecordStore

with closing(RecordStore(Path("scores.sqlite"))) as store:
    slot = store.addRecord(b"12")
    store.setRecord(slot, b"18")
    print(slot, store.getRecord(slot))
```

The command uses a temporary file. The snippet persists a local file. Use a fresh path per store. This Python subset takes whole byte strings, returns bytes even for empty records and raises KeyError for missing IDs. It omits Java overloads, sharing, listeners, enumeration and device storage limits. It cannot read a handset database.

## A repository as a 2011 client saw it

```sh
python lab/github_v2.py < lab/repository.json
```

In PowerShell use `Get-Content -Raw lab/repository.json | python lab/github_v2.py`. The fixture is synthetic. For live public data with an already configured GitHub CLI run

```sh
gh api repos/octocat/Hello-World | python lab/github_v2.py
```

[GitHub retired v2](https://github.blog/news-insights/github-api-v2-end-of-life/). A [period response](https://stackoverflow.com/questions/6657258/web-scraping-using-ruby) shows a repository wrapper and flat owner. The adapter reads [current REST JSON](https://docs.github.com/en/rest/repos/repos#get-a-repository), copies five scalar fields, flattens owner.login and renames html_url and forks_count. Counts are current. Watchers, dates and fields with ambiguous historical meaning are omitted. No URL routing, credentials, server, or write operations. The adapter reads at most 1 MiB plus one overflow byte from standard input.
