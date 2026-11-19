# HIG Technologies index

> **Sources:** HIG Technologies section (snapshot 19 Nov 2026), each summarised in our own words. ·
> **Live check:** `python3 scripts/hig.py get <slug>`

These pages cover Apple technologies your design might integrate (payments, sign-in, Siri, Maps, CarPlay…).
They are not bundled in detail: when a design touches one, **fetch the live page** before designing that part —
several carry legal or App Review requirements (Apple Pay marks, Sign in with Apple buttons, In-App Purchase
wording, HealthKit and HomeKit naming), where a wrong guess gets an app rejected.

| Technology | Slug | What the page covers |
|---|---|---|
| AirPlay | `airplay` | Streaming audio and video from iPhone, iPad, Mac or Apple TV to Apple TV, HomePod and AirPlay speakers and TVs. |
| Always On | `always-on` | How your interface should look while the display stays on but the person isn't interacting. |
| App Clips | `app-clips` | Small, instantly available slices of an app or game for a quick task or a demo. |
| Apple In-App Purchase | `apple-in-app-purchase` | Selling digital content and subscriptions inside the app. |
| Apple Pay | `apple-pay` | Paying for physical goods, services, donations and subscriptions in apps and on the web. |
| Augmented reality | `augmented-reality` | Placing virtual content convincingly in the real world. |
| CareKit | `carekit` | Apps that help people follow care plans for chronic conditions, recovery or wellness goals. |
| CarPlay | `carplay` | Apps on a car's built-in display: navigation, calls, messages, audio, with minimal driver distraction. |
| Game Center | `game-center` | Apple's social layer for games: progress, achievements, friends and discovery. |
| Generative AI | `generative-ai` | Designing features that generate content or act intelligently, and doing it responsibly. |
| HealthKit | `healthkit` | Reading and writing the shared store of health and fitness data on iPhone, iPad and Apple Watch. |
| HomeKit | `homekit` | Controlling home accessories from apps, Siri and the Home app. |
| iCloud | `icloud` | Keeping people's content available on all their devices without manual syncing. |
| ID Verifier | `id-verifier` | Reading mobile IDs in person with just an iPhone. |
| iMessage apps and stickers | `imessage-apps-and-stickers` | Apps and sticker packs that live inside Messages conversations. |
| Live Photos | `live-photos` | Showing and working with photos that include a few seconds of motion and sound. |
| Mac Catalyst | `mac-catalyst` | Bringing an iPad app to the Mac so it feels at home there. |
| Machine learning | `machine-learning` | Features that learn from data and usage to improve the experience. |
| Maps | `maps` | Showing geographic data, outdoors or indoors, in an app or on a website. |
| NFC | `nfc` | Exchanging data with tags and devices held very close to the phone. |
| Photo editing | `photo-editing` | Extensions that edit photos and videos inside the Photos app. |
| ResearchKit | `researchkit` | Apps that let people take part in medical research studies. |
| SharePlay | `shareplay` | Shared activities across devices: watching, listening, playing or working together. |
| ShazamKit | `shazamkit` | Recognising audio against Shazam's catalog or a custom one. |
| Sign in with Apple | `sign-in-with-apple` | A private, quick account sign-in for apps and websites, with Apple's required button styles. |
| Siri | `siri` | Making the app's actions and information available through Siri. |
| Tap to Pay on iPhone | `tap-to-pay-on-iphone` | Letting merchants take contactless payments on an iPhone with no extra hardware. |
| VoiceOver | `voiceover` | Making the interface fully usable with Apple's screen reader. |
| Wallet | `wallet` | Passes, cards, tickets, IDs and keys stored on iPhone and Apple Watch. |

## Pages with strict artwork or wording rules

Treat these as **fetch before you draw**: Apple Pay (`apple-pay`), Sign in with Apple (`sign-in-with-apple`),
Apple In-App Purchase (`apple-in-app-purchase`), Wallet (`wallet`), Maps (`maps`), CarPlay (`carplay`),
HealthKit (`healthkit`), HomeKit (`homekit`), AirPlay (`airplay`), Game Center (`game-center`), Siri (`siri`),
and Generative AI (`generative-ai`). Use Apple's official buttons, marks and API-drawn controls; never redraw them.
Apple's marketing resources and trademark rules live outside the HIG (Apple Design Resources and
Apple's trademark guidelines): never place the Apple logo or Apple product images in a generated UI.
