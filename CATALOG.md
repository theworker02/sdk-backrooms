# The stacks

[Entrance](README.md) · [Working examples](lab/README.md) · [Raw catalog](catalog.json)

An **Archive** year belongs to the item record. It does not establish a release date or a shutdown. Numbered links open evidence. The last column is our assessment.

**Built** · runnable subset &nbsp; **Port** · bounded rewrite idea &nbsp; **Model** · simulated behavior &nbsp; **Study** · more evidence needed

- [Objects with screens](#objects-with-screens)
- [Phones before the app store](#phones-before-the-app-store)
- [Sound, motion and unusual input](#sound-motion-and-unusual-input)
- [Desktop and graphics](#desktop-and-graphics)
- [Lost services and browser tools](#lost-services-and-browser-tools)
- [Later SDK retirements](#later-sdk-retirements)

## Objects with screens

Artifact and sources | What survives | What to try
---|---|---
**Fossil Wrist PDA SDK**<br>Archive 2005 · [1](https://archive.org/details/PDASDK) · [2](https://www.palminfocenter.com/news/8375/end-of-the-line-for-the-fossil-wrist-pda/) | Palm OS on a wrist. The listing describes watch-face samples and a customized emulator. | **Model** · Draw a new face in 160 × 160 pixels and measure how many digits stay readable.
**Timex Data Link USB WristApp SDK**<br>Archive 2003 · [1](https://archive.org/details/timex-datalink-usb-wristapp-sdk) · [2](https://assets.timex.com/developer/developer_downloads/Getting_Started.pdf) | A watch with assembly-language apps and a PC configuration interface. | **Model** · Step through a custom counter with button events. Keep USB transfer outside the demo.
**Sony Ericsson CAR-100 · SDK sample**<br>Archive 2003 · [1](https://archive.org/details/bluetooth-car) · [2](https://www.geekzone.co.nz/content.asp?contentid=1741) | A phone keypad drove a miniature Bluetooth car. This record is the sample alone. | **[Built](lab/README.md)** · Replay the seven documented keys on a text grid. The turning model is invented.
**C-Pen SDK 1.11**<br>Archive 2001 · [1](https://archive.org/details/cpen-sdk-1-11-unicode) | A pen scanner with a separate Unicode support package. | **Model** · Feed simulated strokes into a text buffer and test accented characters across chunks.
**Aastra IP Phone XML API**<br>Archive 2005 · [1](https://archive.org/details/aastra_pa-001004-00-00-xml-api-guide) · [2](https://archive.org/details/aastra_pa-001004-00-02-xml-development-guide) | Applications sent menus to office telephones. A second guide survives from 2006. | **[Built](lab/README.md)** · Preview TextMenu documents as a desk-phone display without contacting any menu destination.
**Casio fx-9860GII add-on SDK**<br>Archive 2007 · [1](https://archive.org/details/fx9860g-sdk) | A graphing calculator add-on environment for C, C++ and assembly. | **Model** · Plot an integer sine table to a monochrome grid. Check rounding near the axes.
**Casio Caleid SDK**<br>Archive 1997 · [1](https://archive.org/details/caladdin) | A Japanese organizer development kit with a simulator. | **Model** · Test truncation of a bilingual address-book entry on a narrow screen.
**TI Avigo 10 freeware SDK**<br>Archive 2003 · [1](https://archive.org/details/avigosdk) | A community kit separate from the commercial Avocet tools. | **Study** · Locate a public event-loop example before translating a memo application.
**Hitachi NPD-10JWL SDK**<br>Archive 2002 · [1](https://archive.org/details/NPD-10JWL_SDK) · [2](https://archive.org/details/NPD-20JWL_SDK) | A Japanese network PDA with a sibling NPD-20JWL kit. | **Study** · Compare the two device manuals before assuming applications are portable.
**Sigmarion III CE 4.10 SDK**<br>Archive 2003 · [1](https://archive.org/details/sig3-ce41-sdk) | A device-specific Windows CE target for embedded Visual C++. | **Model** · Make a keyboard-only appointment editor for a wide handheld screen.
**TomTom Navigator SDK 3**<br>Archive 2004 · [1](https://archive.org/details/ttnavsdk3_manual_3.0_193) | A navigation SDK preserved as a manual. | **Study** · Extract a documented command and compare its inputs against synthetic addresses.
**OpenTV SDK 3.2**<br>Archive 2008 · [1](https://archive.org/details/optv_sdk32_gnu_cd) | The surviving disc covers GNU toolchain sources for interactive TV. | **Study** · Inventory compiler targets. The disc alone cannot demonstrate a set-top runtime.
**NUON SDK Release 2**<br>Archive 2001 · [1](https://archive.org/details/nuon-sdk-2) | A development environment for the NUON console platform. | **Study** · Find a public input specification before attempting a controller event viewer.
**WonderWitch SDK update**<br>Archive 2002 · [1](https://archive.org/details/wonderwitch-wwupdate-20020713) | A handheld development update accompanied by a bitmap utility. | **Study** · Identify the bitmap layout before writing a viewer for original test tiles.
**Gemei A330 SDK**<br>Archive 2010 · [1](https://archive.org/details/gemei-a330-sdk-20101106) | A 2010 handheld kit with sparse item notes. | **Study** · Seek a public display specification before committing to a framebuffer model.

## Phones before the app store

Artifact and sources | What survives | What to try
---|---|---
**Nokia 9110 Communicator SDK**<br>Archive 2000 · [1](https://archive.org/details/NOKIA9110SDK0006260948) · [2](https://archive.org/details/nokia-9110sdk) | GEOS applications for a folding keyboard phone. | **Model** · Reflow a single mail draft between a preview and an editor.
**Nokia 9210 SDK 1.0**<br>Archive 2001 · [1](https://archive.org/details/Nokia_9210_SDK_for_the_Symbian_Platform_Version_1.0) · [2](https://archive.org/details/Nokia_9210_SDK_for_the_Symbian_Platform_BETA_VERSION_0.2) | The Communicator moved to Symbian. A beta disc survives too. | **Study** · Compare the retail and beta documentation for changes to view activation.
**Psion EPOC32 R5 C++ SDK**<br>Archive 2002 · [1](https://archive.org/details/epoc32-cpp-sdk) | A handheld C++ environment from the EPOC family. | **Model** · Demonstrate switching between two document views while preserving selection.
**Qualcomm BREW 1.1**<br>Archive 2001 · [1](https://archive.org/details/brew_1.1_sdk) | A mobile runtime kit with resource editors and device simulators. | **Model** · Drive a synthetic app through launch, interruption and resume. Verify event names separately.
**Ericsson WAP IDE SDK 2.1**<br>Archive 2000 · [1](https://archive.org/details/ericsson-wap-ide-sdk-2.1) | A development environment for early mobile browsing. | **Port** · Parse one WML deck and follow internal card links without a gateway.
**Openwave SDK 6.22**<br>Archive 2001 · [1](https://archive.org/details/openwave-sdk-622) | An alternative toolkit for the mobile browser era. | **Model** · Compare back navigation in two local decks with different history policies.
**Nokia 3410 SDK**<br>Archive 2002 · [1](https://archive.org/details/nokia-3410-sdk-original-setup.exe) | An early handset emulator and setup package. | **Model** · Try a three-item menu with only scroll and select actions.
**Nokia Series 40 Concept SDK**<br>Archive 2002 · [1](https://archive.org/details/nokia-s40-concept-sdk) | A concept release whose listing identifies a Java ME installation guide. | **Study** · Determine the supported profile from the guide before selecting test MIDlets.
**Nokia 3510i Content Authoring SDK**<br>Archive 2003 · [1](https://archive.org/details/3510i-ca-sdkguide) | The user guide survives separately from the installer. | **Port** · Build a media checklist from documented constraints and test a boundary-size image.
**Nokia 7210 Content Authoring SDK**<br>Archive 2003 · [1](https://archive.org/details/7210-sdk-install) | Its simulator handled browsing and incoming messages even though calling was inoperative. | **Model** · Replay a synthetic incoming message during a browsing session.
**Nokia 7600 MMS Concept SDK β0.2**<br>Archive 2003 · [1](https://archive.org/details/n7600_mms_concept_sdk_b0_2) | An experimental multimedia message toolkit. | **Port** · Turn a local SMIL slide sequence into a table of text and image durations.
**Symbian UIQ SDK Release 2**<br>Archive 2003 · [1](https://archive.org/details/symbian-os-v-7.0-uiq-sdk-release-2) | A Symbian OS 7.0 user interface kit with an update. | **Model** · Compare pen selection and keypad traversal on one contact list.
**Sony Ericsson P900 J2ME SDK**<br>Archive 2004 · [1](https://archive.org/details/sony-ericsson-p900-j2me-sdk) | The package lists JSR-82 Bluetooth stubs and a MIDP 2 guide. | **Model** · Replay synthetic device discovery, including duplicate names and cancellation.
**S60 2nd Edition FP2 SDK**<br>Archive 2004 · [1](https://archive.org/details/s60_sdk_v22_cw_26) | A CodeWarrior target for Symbian C++ applications. | **Study** · Find an open example and isolate platform-specific project settings.
**Nokia Series 90 MIDP SDK beta**<br>Archive 2004 · [1](https://archive.org/details/nokia-s90-sdk) | A standalone MIDlet emulator for Series 90. | **Model** · Exercise pointer and keypad input against the same wide canvas.
**S60 3rd Edition SDK**<br>Archive 2006 · [1](https://archive.org/details/S603rdSDKV1.0) | A C++ toolkit targeting Symbian 9.1. | **Study** · Compare project metadata across the second and third editions before porting.
**Sony Ericsson K700 Java ME SDK**<br>Archive 2006 · [1](https://archive.org/details/se_javame_sdk) | A device-specific Java workflow involving application descriptors. | **Port** · Check a JAD file against the exact byte length of a local JAR.
**Qtopia Greenphone SDK**<br>Archive 2006 · [1](https://archive.org/details/qtopia-greenphone-sdk) | Trolltech’s phone development environment. | **Model** · Recreate a missed-call list with keyboard focus and simulated incoming calls.
**Series 40 5th Edition SDK**<br>Archive 2007 · [1](https://archive.org/details/S405thSDKV1.0) | The archive describes a Nokia 6267 profile. Series 40 and S60 are distinct targets. | **Model** · Compare how many rows of the same menu fit each display profile.
**Sony Ericsson Java ME SDK 2.5.0.3**<br>Archive 2009 · [1](https://archive.org/details/102089-semc_java_me_cldc_sdk_2_5_0_3.zip) | A 2009 vendor release alongside Sun’s general-purpose tools. | **Study** · Compare supported optional packages with the standard toolkit.
**Sun Java ME SDK 3.0**<br>Archive 2009 · [1](https://archive.org/details/sun_java_me_sdk-3_0-win) · [2](https://docs.oracle.com/javame/config/cldc/ref-impl/midp2.0/jsr118/javax/microedition/rms/RecordStore.html) | MIDP applications could save byte records under stable numeric IDs. | **[Built](lab/README.md)** · Add, delete and reopen records with a local SQLite implementation of part of RMS.
**Series 40 6th Edition SDK**<br>Archive 2010 · [1](https://archive.org/details/s-40-6th-edition-sdk) | A late Series 40 kit dated 2010 in the archive. | **Study** · Check optional package support before reusing a fifth-edition sample.
**Danger Hiptop SDK 5.0**<br>Archive 2009 · [1](https://archive.org/details/danger-sdk-5.0-build-270115) · [2](https://www.t-mobile.com/news/press/statement-danger-service-for-t-mobile-sidekick) | Build 270115 for the Sidekick era. T-Mobile ended the Danger data service in 2011. | **Model** · Queue messages offline and reconcile two synthetic inboxes after reconnect.
**Microsoft Pocket PC 2003 SDK**<br>Archive 2003 · [1](https://archive.org/details/PocketPC2003SDK) · [2](https://learn.microsoft.com/en-us/lifecycle/products/windows-mobile-2003) | A stylus-era Windows target. Microsoft lists extended support for Windows Mobile 2003 through 2014. | **Model** · Show how a software keyboard changes the visible part of a form.
**Android SDK 1.0 R1/R2**<br>Archive 2008 · [1](https://archive.org/details/android-sdk-windows-1.0_r1) | Early snapshots of a platform that continued to evolve. | **Port** · Compare manifest permissions in two local XML files without installing an APK.
**Simplewire Perl SMS SDK**<br>Archive 2001 · [1](https://archive.org/details/tucows_221583_Simplewire_Perl_SMS_Software_Development_Kit) | A Perl abstraction over XML text-message requests. | **Model** · Render a synthetic outbox and inspect XML escaping. Send nothing.

## Sound, motion and unusual input

Artifact and sources | What survives | What to try
---|---|---
**Microsoft Agent SDK**<br>Archive 1999 · [1](https://archive.org/details/microsoftagentsoftwaredevelopmentkit) · [2](https://learn.microsoft.com/en-us/windows/win32/lwef/microsoft-agent) | Desktop characters combined speech and animation. Microsoft marked Agent deprecated with Windows 7. | **Model** · Queue speech and gestures for an original character and test cancellation.
**SideWinder Force Feedback SDK 1.1**<br>Archive 1997 · [1](https://archive.org/details/sidewinder-force-feedback-sdk-programmers-reference) | A programmer’s reference for DirectInput-compatible physical effects. | **Port** · Graph an effect envelope over time using synthetic values. No device output.
**CYBERIMPACT SDK 2.0B2**<br>Archive 1997 · [1](https://archive.org/details/cisdk20b2_exe) | A vendor-independent approach to force feedback. | **Study** · Compare effect terminology with SideWinder before claiming interchangeability.
**CyberShades SDK**<br>Archive 1995 · [1](https://archive.org/details/cybershades_sdk) | Stereoscopic imagery for PC software. | **Model** · Calculate the left and right screen coordinates of a point at several depths.
**Cool Edit 96 plug-in SDK**<br>Archive 1996 · [1](https://archive.org/details/CoolEditPluginSDK96) | Separate file filters and audio transforms for 16- and 32-bit hosts. | **Port** · Implement a gain transform over generated PCM and compare clipping at both limits.
**Turtle Beach WaveFront SDK**<br>Archive 1996 · [1](https://archive.org/details/wfsdk095) | A synthesizer interface spanning several programming environments. | **Model** · Build a patch browser with generated instrument names and bank changes.
**Virtual Sampler SDK 1.3**<br>Archive 2000 · [1](https://archive.org/details/vssdk13_zip) | A MIDI-driven software wavetable engine for Windows. | **Model** · Trigger an original waveform at two pitches and compare sample counts.
**Real Visualization SDK v2**<br>Archive 2000 · [1](https://archive.org/details/RealVisSDKv2_20251002) · [2](https://archive.org/details/RealVisSDKv2_20251003) | A guide for RealPlayer and RealJukebox visual plug-ins. | **Model** · Convert generated audio windows into eight level bars and test silence.
**RealText 3D Content Developer Kit**<br>Archive 1999 · [1](https://archive.org/details/cdk_20240829) | An extension for animated text inside RealPlayer SMIL presentations. | **Port** · Read timing cues into a plain transcript while leaving 3D effects out.
**RealSystem G2 SDK**<br>Archive 2000 · [1](https://archive.org/details/rsg2sdk_r4) | An extensible streaming media environment. | **Study** · Identify public callback documentation before modeling player buffering.
**RealSystem Producer 8.51 SDK**<br>Archive 2001 · [1](https://archive.org/details/RealSystemProducer851SDK) | An encoding interface combining media with timed events. | **Model** · Interleave a synthetic clip and captions and print a timeline without encoding.
**Klangfarben SDK**<br>Archive 2003 · [1](https://archive.org/details/tucows_239947_Klangfarben_SDK) | A real-time multimedia authoring language and renderer. | **Study** · Locate a grammar and a licensed example before writing a parser.
**Creative ISACT 1.6.3**<br>Archive 2006 · [1](https://archive.org/details/CreativeLabs-ISACT-163) | Interactive audio authoring middleware with a tutorial and SDK. | **Model** · Switch between original ambient loops when a simulated room changes.
**Microsoft Speech SDK 5.1**<br>Archive 2001 · [1](https://archive.org/details/speechsdk51msm) | A desktop speech development release. | **Model** · Replay word-boundary events against a local transcript for highlighting.
**Speech Application SDK 1.1**<br>Archive 2005 · [1](https://archive.org/details/X11-16862) | A Speech Server 2004 R2 development package. | **Model** · Walk a voice menu using typed responses and a timeout event.
**Tablet PC Edition SDK 1.7**<br>Archive 2006 · [1](https://archive.org/details/microsoft-windows-xp-tablet-pc-edition-sdk-1.7-english) | Pen input on Windows XP tablets. | **Model** · Replay timestamped strokes and compare their bounds after resizing.

## Desktop and graphics

Artifact and sources | What survives | What to try
---|---|---
**Microsoft OS/2 SDK 1.00**<br>Archive 1987 · [1](https://archive.org/details/ms-os2-sdk-1.00) | A May 1987 kit with a prerelease system according to the archive. | **Study** · Trace one documented window message from dispatch to redraw.
**Windows for Pen Computing SDK**<br>Archive 1991 · [1](https://archive.org/details/windows-for-pen-computing-build-61) | A 1991 beta for pen-driven Windows software. | **Model** · Separate short taps from long strokes with a visible duration threshold.
**GEOS 2.0 SDK beta booklet**<br>Archive 1993 · [1](https://archive.org/details/geos-2.0-sdk-beta-version-booklet-c-1993-geoworks) | A 1993 development booklet that predates the Communicator kits. | **Study** · Compare supported host tools with the Nokia 9110 documentation.
**QuickTime 2.0 Developer Kit**<br>Archive 1995 · [1](https://archive.org/details/QuickTime20DeveloperKit) | A 1995 disc for an early generation of QuickTime. | **Port** · List atom types and lengths in a tiny synthetic movie, including a truncated atom.
**ATI 3D RAGE Pro SDK**<br>Archive 1997 · [1](https://archive.org/details/3drageprow-95-sdk-4.1zip) | A hardware-specific kit with 3D CIF documentation. | **Study** · Inventory the documented vertex formats and compare them with Glide.
**3dfx Glide 3.00**<br>Archive 1998 · [1](https://archive.org/details/3dfx-glide-sdk-300) | A Windows-era API for 3dfx graphics hardware. | **Model** · Rasterize one colored triangle in software and compare edge rules.
**Superscape VRT 5.71**<br>Archive 1998 · [1](https://archive.org/details/sdk571) | A manual for a virtual-reality authoring suite. | **Study** · Determine which transform operations are documented before building a scene reader.
**DirectX 8.0 SDK**<br>Archive 2000 · [1](https://archive.org/details/direct-x-8) | A particular generation of Microsoft multimedia tooling. | **Model** · Show the results of applying two texture stages to a single pixel.
**Amiga Anywhere SDK**<br>Archive 2001 · [1](https://archive.org/details/amiga-party-pack) | A Windows-hosted kit for the Amiga DE environment. | **Study** · Separate portable application calls from host-specific assumptions.
**Macromedia Central 1.5**<br>Archive 2004 · [1](https://archive.org/details/Central1.5SDK) | A desktop application development extension for Flash MX 2004. | **Model** · Run two simulated local panels with a common unread count.
**Netscape 8 Theming Fusion SDK**<br>Archive 2005 · [1](https://archive.org/details/ns-theme-sdk) | A toolkit devoted to browser themes. | **Port** · List image references in a local stylesheet and report missing files.
**PlayFirst Playground SDK**<br>Archive 2008 · [1](https://archive.org/details/PlayFirstPlaygroundSDK) · [2](https://archive.org/details/playground-sdk-2pdf) | A game engine with a separately cataloged API overview. | **Study** · Identify a documented scene transition to reproduce using original content.
**Adobe AIR SDK · 2008**<br>Archive 2008 · [1](https://archive.org/details/adobe-air_202507) | An early desktop runtime kit. This entry covers the historical release only. | **Port** · Read an application descriptor and report the requested initial window dimensions.
**Kinect for Windows SDK collection**<br>Archive 2011 · [1](https://archive.org/details/kinect-software-developer-kit) | A collection spanning beta releases through 2.0. The record date cannot date every version. | **Model** · Replay a synthetic sequence of joint coordinates and flag dropped frames.

## Lost services and browser tools

Artifact and sources | What survives | What to try
---|---|---
**GitHub API v2**<br>Retired 2012 · [1](https://github.blog/news-insights/github-api-v2-end-of-life/) · [2](https://stackoverflow.com/questions/6657258/web-scraping-using-ruby) · [3](https://docs.github.com/en/rest/repos/repos#get-a-repository) | Repository lookups once returned an owner string inside a repository envelope. | **[Built](lab/README.md)** · Project a subset of modern public metadata back into the older JSON shape.
**Google Desktop SDK**<br>Retired 2011 · [1](https://googleblog.blogspot.com/2011/09/fall-spring-clean.html) | The shutdown covered gadgets, plug-ins and APIs. | **Model** · Index a folder of synthetic notes and show a desktop-style search result.
**Google Maps API for Flash**<br>Deprecated 2011 · [1](https://googleblog.blogspot.com/2011/09/fall-spring-clean.html) | ActionScript applications once embedded Google Maps. | **Model** · Replay zoom events as a numeric log without requesting tiles.
**Google Gears**<br>Withdrawn 2011 · [1](https://googleblog.blogspot.com/2011/11/more-spring-cleaning-out-of-season.html) | A browser extension supplied offline capabilities to web apps. | **Model** · Copy a local reading list into SQLite and replay edits after a simulated disconnect.
**Google Wave**<br>Read-only 2012 · [1](https://googleblog.blogspot.com/2011/11/more-spring-cleaning-out-of-season.html) | A hosted collaboration system with threaded edits. | **Model** · Replay a conversation from an original event log. Omit federation.
**Google Image Charts**<br>Deprecated 2012 · [1](https://developers.googleblog.com/changes-to-deprecation-policies-and-api-spring-cleaning/) | Chart requests encoded visual choices in a URL. | **Port** · Read a subset of bar chart parameters and output an accessible table.
**Google Moderator API**<br>Deprecated 2012 · [1](https://developers.googleblog.com/changes-to-deprecation-policies-and-api-spring-cleaning/) | Questions and votes could be integrated with other applications. | **Model** · Rank synthetic questions and show ties explicitly.
**Google Finance API**<br>Deprecated · [1](https://developers.googleblog.com/changes-to-deprecation-policies-and-api-spring-cleaning/) | Portfolio integrations depended on a hosted API. | **Model** · Import synthetic transactions and display holdings without fetching quotes.
**FeedBurner Administrative APIs**<br>Deprecated · [1](https://developers.googleblog.com/changes-to-deprecation-policies-and-api-spring-cleaning/) | Feed administration was separate from serving feed content. | **Model** · Compare two local feed configurations and list changes.
**Google Search API for Shopping**<br>Shutdown announced 2013 · [1](https://blog.google/company-news/inside-google/company-announcements/a-second-spring-of-cleaning/) | Product lookup depended on a remote product index. | **Model** · Query a fixed inventory with explicit price bounds.
**Google+ legacy APIs**<br>Retired 2019 · [1](https://developers.google.com/+/api-shutdown) | Google closed the legacy platform APIs in March 2019. | **Model** · Read a user-owned export and count posts by month.
**Mozilla Add-on SDK**<br>Deprecated · [1](https://github.com/mozilla/addon-sdk) · [2](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Releases/57) | Legacy extensions used modules that modern Firefox extensions cannot assume. | **Port** · Inventory module imports in source files before a WebExtensions port.
**Microsoft Silverlight**<br>Support ended 2021 · [1](https://learn.microsoft.com/en-us/lifecycle/announcements/silverlight-end-of-support) | The browser plug-in runtime reached end of support. | **Port** · Inspect a small XAML layout and report its text hierarchy. Never execute bindings.
**Apple iSync Plug-in Maker**<br>Archived guide · [1](https://developer.apple.com/library/archive/documentation/Syncing/Conceptual/TramontanePluginBuilderUserGuide/) | Device plug-ins described how phones synchronized with a Mac. | **Model** · Compare synthetic address-book fields on the two sides of a sync.
**Apple Dashcode**<br>Archived guide · [1](https://developer.apple.com/library/archive/documentation/AppleApplications/Conceptual/Dashcode_UserGuide/Contents/Resources/en.lproj/MakingaWidgetwithDashcode/MakingaWidgetwithDashcode.html) | Dashcode helped developers create Dashboard widgets. | **Port** · Extract a widget title and size from its property list without loading scripts.
**Quartz Composer**<br>Retired guide · [1](https://developer.apple.com/library/archive/documentation/GraphicsImaging/Conceptual/QuartzComposer/qc_intro/qc_intro.html) | Mac applications could host visual compositions. | **Model** · Evaluate a time input and interpolate a color without loading plug-ins.

## Later SDK retirements

Artifact and sources | What survives | What to try
---|---|---
**Twitter Kit for Android**<br>Archived 2019 · [1](https://github.com/twitter-archive/twitter-kit-android) | A native integration for Android applications. | **Study** · Render an original offline post with missing media.
**Twitter Kit for iOS**<br>Archived 2019 · [1](https://github.com/twitter-archive/twitter-kit-ios) | A parallel integration for Apple devices. | **Study** · Test truncation and accessibility labels using local text.
**Bot Framework SDK v3**<br>Support ended 2019 · [1](https://github.com/microsoft/BotBuilder-V3) | The maintainers distinguish client retirement from bot availability. | **Study** · Replay a saved dialog transcript through a local state machine.
**React Native FBSDK**<br>Archived 2021 · [1](https://github.com/facebookarchive/react-native-fbsdk) | A bridge between JavaScript and mobile SDKs. | **Study** · Inventory native bridge calls before choosing replacements.
**Azure Storage for Python · legacy**<br>Retired 2024 · [1](https://github.com/Azure/azure-storage-python) | The legacy package family reached retirement. | **Study** · Group imports by blob, queue and file operations.
**AWS SDK for JavaScript v2**<br>Support ended 2025 · [1](https://github.com/aws/aws-sdk-js) | The successor uses modular service clients. | **Study** · Count service constructors in a project before moving to v3.
**AWS SDK for Go v1**<br>Support ended · [1](https://github.com/aws/aws-sdk-go) | The vendor points to Go v2. | **Study** · Identify session setup calls and review configuration assumptions.
**AWS SDK for Java 1.x**<br>Support ended 2025 · [1](https://github.com/aws/aws-sdk-java) | The vendor points to Java 2.x. | **Study** · Classify legacy imports by service and flag custom request handlers.
**PayPal PHP SDK**<br>Deprecated · [1](https://github.com/paypal/PayPal-PHP-SDK) | The maintainer recommends the Server SDK. | **Study** · Compare serialized synthetic order fields without initiating payment.
**Google Generative AI Python**<br>Deprecated · [1](https://github.com/google-gemini/deprecated-generative-ai-python) | The replacement is the unified GenAI SDK. | **Study** · Compare local request shapes for a text-only prompt.
**Google Generative AI JS**<br>Deprecated · [1](https://github.com/google-gemini/deprecated-generative-ai-js) | The JavaScript client also moved to the unified SDK. | **Study** · Replay synthetic streaming chunks and check final text assembly.
**Segment Analytics iOS**<br>End announced 2026 · [1](https://github.com/segmentio/analytics-ios) | The maintainer points to Analytics-Swift. | **Study** · Compare synthetic event property types before migration.
**Segment Analytics Android**<br>End announced 2026 · [1](https://github.com/segmentio/analytics-android) | The maintainer points to Analytics-Kotlin. | **Study** · Compare two offline batches for timestamp and ordering changes.
