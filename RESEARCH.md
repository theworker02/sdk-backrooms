# Research log · 13 December 2026

[Catalog](CATALOG.md) · [Reconstruction notes](lab/README.md)

## Finding the kits

The first pass used the [Internet Archive advanced search](https://archive.org/advancedsearch.php) metadata API with this query.

```
(title:(SDK) OR title:("software development kit") OR title:("developer kit")) AND (mediatype:software OR mediatype:texts)
```

The response contained **2,145 records**. We filtered titles and examined selected descriptions. The selection includes 71 primary archive listings, 55 with record dates from 2000 through 2010 inclusive. The rest of the catalog comes from maintainer repositories, technical documents and retirement notices. The search included unrelated acronym matches, duplicate versions and recent software. It missed kits without the search terms in their titles. It is a discovery sample, not a count of abandoned SDKs.

Archive years use the metadata date field. Contributors can date a disc, manual, release or collection differently. For example, the Kinect collection spans multiple versions. [OS/2 SDK 1.00](https://archive.org/details/ms-os2-sdk-1.00) establishes an example of SDK terminology in 1987, without establishing the first use of the term. Archive links point to item descriptions. We did not examine binary contents, establish authenticity or verify redistribution rights.

## Follow the evidence

- **A watch on each wrist.** [Timex’s own developer introduction](https://assets.timex.com/developer/developer_downloads/Getting_Started.pdf) distinguishes writing a WristApp in assembly from configuring an existing watch app on a PC. [Fossil coverage](https://www.palminfocenter.com/news/8375/end-of-the-line-for-the-fossil-wrist-pda/) describes a 160 × 160 Palm device and reports apparent discontinuation. A useful comparison would implement the same counter under both input models. Neither needs original watch firmware.
- **A phone without its cloud.** The [2009 Danger kit](https://archive.org/details/danger-sdk-5.0-build-270115) and [T-Mobile statement](https://www.t-mobile.com/news/press/statement-danger-service-for-t-mobile-sidekick) answer different questions. The first identifies a build. The second dates loss of a specific service to May 31, 2011. An offline inbox can illustrate delayed synchronization. It cannot restore a subscriber account.
- **One name, two platforms.** Compare the [9110 kit](https://archive.org/details/NOKIA9110SDK0006260948) with the [9210 kit](https://archive.org/details/Nokia_9210_SDK_for_the_Symbian_Platform_Version_1.0). A similar folding computer can hide a change from GEOS to Symbian. A shared mail draft makes a better first test than assuming binary compatibility.
- **A phone that cannot call.** The [7210 description](https://archive.org/details/7210-sdk-install) explicitly separates browsing and message reception from calling. A first reconstruction could replay an incoming multimedia slide during browsing. Validate the order and duration of each slide using original test data.
- **A second life for visualizers.** Pair the [Real Visualization guide](https://archive.org/details/RealVisSDKv2_20251002) with the [SDK listing](https://archive.org/details/RealVisSDKv2_20251003). Before implementing a plug-in interface, verify the buffer layout and timing. A first test should feed silence, a single tone and two simultaneous tones into an independent level display.

## Adding an entry

1. Add one object to [catalog.json](catalog.json) with a unique name, an existing room, evidence label, short historical note, level, concrete experiment and public HTTPS references. Prefer original manuals or retirement announcements. Use a stable item link for archival material. Avoid unauthorized dumps, binary mirrors of uncertain provenance where a manual exists, and any download requiring credentials.
2. Label a listing **Archive YYYY** unless you have independent status evidence. A retired guide says nothing conclusive about a service. A repository archive does not imply that already-installed code stopped working.
3. Choose **Study** when the interface needs documentation, **Model** for an illustrative simulation, **Port** for a specific rewrite proposal or **Built** for tested code documented on the bench. Proposed ports have not been validated against original devices.
4. Run `python shelves.py --build` and `python -m unittest -v`. Update the README counts and this research log if the collection changes. Check the new links manually. Automated tests validate index structure and consistency, not external availability.

Use original fixtures. Never submit credentials, private messages, proprietary binaries, copied manuals or vendor graphics. Respect upstream rights. No open-source license has been selected for this repository yet.
