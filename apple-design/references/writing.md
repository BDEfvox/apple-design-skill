# Writing for Interfaces

> **Sources:** HIG `writing`, `inclusion` (snapshot 19 Nov 2026) ·
> Talks: Craft clear names for features and labels (2026), Make a big impact with small writing changes (2025),
> Add personality to your app through UX writing (2024), Writing for interfaces (2022), Writing great alerts (2017) ·
> **Live check:** `python3 scripts/hig.py get writing`

Use this file to write or review every string in a UI: labels, buttons, alerts, errors, empty states, onboarding, permission text, names.
Component behaviour (alert layout, button roles) is in `components-actions-presentation.md`; inclusive wording and VoiceOver labels in `accessibility-inclusion.md`.

## 1. Voice and tone

**Rules**
- **Define the app's voice first, then vary tone by situation.** Voice is the constant (who is talking, which vocabulary); tone is how it adapts to the moment. `[writing]` `[talk: Add personality, 2024]`
- **Keep a list of common terms** and refer to it so language stays consistent. `[writing]`
- **Match tone to context.** A fall-detection message is direct and calm ("It looks like you've taken a hard fall"); a Move-streak message is light and congratulatory. Ask what the person is doing, in the world and in the app. `[writing]` `[talk: Writing for interfaces, 2022]`
- **Find the voice with an exercise:** imagine the app as a person, list adjectives on sticky notes, group them into themes, keep the two or three key attributes. Words that fit no group still guide word choice. `[talk: Add personality, 2024]`
- **Tune tone by turning qualities up or down.** Apple's voice rests on clarity, simplicity, friendliness and helpfulness. Pick four qualities for your voice, place them on a spectrum, decide the balance the situation needs, then write. Simplicity and friendliness pull against each other (extra friendly words cost simplicity). Some qualities, such as smartness, stay always on. `[talk: Add personality, 2024]`

| Situation | Turn up | Turn down | Example from the talk |
|---|---|---|---|
| Celebration | Friendliness | Helpfulness | "Don't stop now!" after a 100th workout; "Three cheers!" |
| Health or risk | Clarity | Friendliness | Heart-rate alert gives figure, time and duration in one sentence |
| No connection | Clarity, helpfulness | Simplicity, friendliness | "Cellular Data is Turned Off" / "Turn on cellular data or use Wi-Fi to access data." |
| New feature | Friendliness, clarity | Simplicity | Headline is the feature name ("Work Focus"), then relatable examples |
`[talk: Add personality, 2024]`

- **Use a welcome screen to show voice,** because it is the first chance to connect. Move from a generic line to one specific to the audience ("Save your money" becomes "Customize your long-term investment strategy" for a smart, motivating investment app). `[talk: Add personality, 2024]`
- **Don't trade usefulness for personality.** Let it shine in special moments only. `[talk: Add personality, 2024]`
- **Use exclamation marks only when the moment earns them,** and sparingly: frequent ones look silly. `[talk: Writing for interfaces, 2022]` `[talk: Add personality, 2024]`

### Personality without jokes that wear thin
- **Be careful with humour.** It is subjective, translates badly, and irritates people who meet it repeatedly. `[inclusion]`
- **Put personality in word choice, framing and rare moments**, not in recurring jokes in errors, empty states or confirmations people see daily. `[judgment]`
- **Playful names and copy are fine when they still explain themselves,** and clarity wins in money, health and risky actions (section 8). `[talk: Craft clear names, 2026]`
- **Whimsical idioms can fail:** the restaurant example "Nothing strike your fancy?" doesn't say what to do and may not translate. `[talk: Writing for interfaces, 2022]`

## 2. Clarity and brevity

- **Be clear: choose words that are easily understood, check each word earns its place, use fewer when you can.** Read it out loud. `[writing]`
- **Know the purpose of each screen, put it first, and cut what doesn't serve it.** Define the purpose of the whole flow too. Info hierarchy carries it (header, then button, then smaller supporting text). `[talk: Writing for interfaces, 2022]`
- **Put the most important information first** and split multiple ideas across screens if needed. `[writing]`
- **Remove filler:** adverbs and adjectives that add nothing, interjections ("oops", "uh oh", "hooray") and pleasantries ("sorry", "please", "thank you") that add no meaning. Words like "simply" and "quickly" can be false for the person's situation. `[talk: Small writing changes, 2025]`
- **Keep a descriptive word when it adds a real fact** ("automatically feed" a pet on a schedule). `[talk: Small writing changes, 2025]`
- **Avoid repetition.** Say each thing once; a headline and body that restate each other should merge ("Delivery delayed 10 minutes"). `[talk: Small writing changes, 2025]`
- **Lead with the why:** "To do or get one thing, first do another thing." "To get reservation updates, enter your phone number." `[talk: Small writing changes, 2025]`
- **Keep a word list:** columns for the term you use, terms you avoid, and a short definition (use "alias"; avoid "Handle", "User Name", "Title"). Add button names and verbs like "find". Check the Apple Style Guide for uncertain terms. `[talk: Small writing changes, 2025]`
- **Write for the device and moment.** Small screens (iPhone, Apple Watch) need brevity; TVs need large, short text and an audience of several viewers; walking or driving means less to read. `[writing]` `[talk: Writing for interfaces, 2022]`
- **Say "tap" on touch devices, not "click".** `[writing]`
- **Use possessives sparingly:** "Favorites", not "Your Favorites". If you use them, be consistent and don't switch perspective. `[writing]`
- **Avoid "we".** It is unclear who "we" is, especially in errors: "Unable to load content", not "We're having trouble loading this content". `[writing]`
- **Use "you", not "the user" or "the player".** `[inclusion]`

## 3. Labels and buttons

**Rules**
- **Start button and link labels with a verb.** It is "almost always best". Prefer "Send" to "Let's do it!". Don't be cute at the expense of clarity. `[writing]`
- **Never use "Click here".** Use a descriptive link ("Learn more about UX Writing"); this matters most for screen readers. `[writing]`
- **Name the action, not Yes/No/OK.** Buttons should make sense when read alone: "Cancel Subscription" / "Keep Subscription". `[talk: Writing for interfaces, 2022]`
- **Use the same name for the same action everywhere** ("Next" on every step of a test). It builds trust. Put button names in the word list. `[talk: Small writing changes, 2025]`
- **Choose one capitalisation style per element type and apply it consistently.** Title case reads formal, sentence case casual. Examples: title case for all alerts, sentence case for all headlines. Apple's sample copy in the talks uses title-style capitalisation for buttons and alert titles ("Add Payment Method", "Start Pairing", "Cancel Subscription"); button labels also have their own HIG rule, so check `python3 scripts/hig.py get buttons`. `[writing]` `[talk: Writing for interfaces, 2022]` `[judgment]`
- **Keep multistep flows consistent.** Begin with something like "Get Started"; choose "Continue" or "Next" (or a label hinting at the next step) and stick with it; end with "Done". `[writing]`
- **Keep one term for one thing through the flow.** The button says "Start Pairing" because the sentence says "pair". `[talk: Add personality, 2024]`
- **Prefer a verb for features the person does,** e.g. "Enhance Dialogue". See section 8. `[talk: Craft clear names, 2026]`
- **Settings labels:** label them practically; if needed add a description of what it does when turned on (people infer off). To send someone to a setting, give a direct link or button instead of describing the path. `[writing]`
- **Text-field hints:** label every field; use hint or placeholder text to show format ("name@example.com") or describe the field ("Your name"). `[writing]`
- **Shorter on small screens:** "Emergency" instead of a sentence on a button. `[talk: Writing for interfaces, 2022]`

## 4. Alerts

**Use when** the person must correct an error, grant access to personal data, or learn of a major update. **Avoid when** the content isn't essential or needed now. `[talk: Writing great alerts, 2017]`

**Rules**
- **Remember alerts are disruptive and lightweight by design.** Ask "do people really need this, and now?" If not a clear yes, don't interrupt. `[talk: Writing great alerts, 2017]`
- **Not for settings, multiple-choice questions, or diagnostics,** and not to expose technical data or error codes. If the alert fills most of the supported area, cut or move the task to a larger element. `[talk: Writing great alerts, 2017]`
- **Prevent instead of scold:** show password rules on the main screen or block invalid input rather than alerting afterwards. `[talk: Writing great alerts, 2017]`
- **Title:** one sentence or less stating the main point; name the specific file or item when several could apply ("Cancel Platinum Subscription?"). `[talk: Writing great alerts, 2017]` `[talk: Writing for interfaces, 2022]`
- **Message:** brief extra info, such as cause or reason, only if needed ("You'll continue to have access until June 21, 2022"). `[talk: Writing great alerts, 2017]` (the date is illustrative)
- **Buttons:** specific, easy to understand, and readable on their own; scanning title + buttons should be enough. Take people to where the fix happens; don't leave them to find the Back button. `[talk: Writing great alerts, 2017]` `[talk: Writing for interfaces, 2022]`
- **A good alert answers three questions:** what happened, why am I seeing this, how do I proceed. `[talk: Writing great alerts, 2017]`
- **Reread the finished alert for ambiguity,** even when each part follows the rules. "Cancel download? … Cancel / OK" is a classic confusing alert. `[talk: Writing great alerts, 2017]`
- **Destructive choices:** in the 2022 example the destructive "Remove" button is red and on the left, and "Cancel" is on the right. Check current placement in `components-actions-presentation.md`; the layout may have changed since. `[talk: Writing for interfaces, 2022]`
- **Avoid "Confirm Cancellation" with Cancel/Confirm buttons.** The word "cancel" has two meanings; name the object and use verb-object buttons. `[talk: Writing for interfaces, 2022]`
- **Use correct spelling, punctuation and formatting; avoid platitudes, jargon and filler.** `[talk: Writing great alerts, 2017]`
- **Choose the right delivery:** notification, alert or action sheet, depending on urgency, context and action required. `[writing]`

## 5. Errors

- **Prevent first; if an error is needed, show it next to the problem,** don't blame, and say what to do. "Choose a password with at least 8 characters" beats "That password is too short". `[writing]`
- **Instruct, don't scold:** "Use only letters for your name" beats "Don't use numbers or symbols"; avoid "Invalid name". `[writing]`
- **Skip "oops!" and "uh-oh".** They sound insincere or patronising and can suggest the problem isn't taken seriously. Use "sorry" and "please" sparingly too. `[writing]` `[talk: Writing for interfaces, 2022]` `[talk: Small writing changes, 2025]`
- **Be direct about the problem in the headline, then give one clear action** ("Cellular Data is Turned Off"). `[talk: Add personality, 2024]`
- **Be specific; no codes.** "Oops! you can't do that / error code 1234567 / Okay, Cancel" fails: no problem named, no action, two buttons that seem identical. `[talk: Writing for interfaces, 2022]`
- **Offer the fix and a way out:** title names the billing problem, message says to add a payment method, buttons "Add Payment Method" (goes straight there) and "Not Now". `[talk: Writing for interfaces, 2022]`
- **If language can't fix an error that affects many people, rethink the interaction.** `[writing]`

## 6. Empty states

- **Give clear next steps on blank screens.** Say what will appear there and how, and add a button or link where possible. `[writing]` `[talk: Writing for interfaces, 2022]`
- **Example:** "No Saved Episodes" / "Save episodes you want to listen to later, and they'll show up here." `[talk: Writing for interfaces, 2022]`
- **Use it to welcome and teach; voice can show,** but content must be useful and fit the context. A completed to-do list can be a moment of celebration. `[writing]` `[talk: Writing for interfaces, 2022]`
- **Don't put crucial information there;** empty states are temporary. `[writing]`
- **Avoid vague whimsy** ("Nothing strike your fancy?" / "Please come back…"). `[talk: Writing for interfaces, 2022]`

## 7. Onboarding and permission strings

- **Define the purpose of the flow and each screen;** tell people why a feature is there ("Reducing screen time is one of the best things you can do before bed"). `[talk: Writing for interfaces, 2022]`
- **Say what happens next.** Anticipate "what comes next?" ("Almost Ready: card activation may take a few minutes. Expect a notification."). Welcome screens work well with a feature heading plus one helpful line. `[talk: Writing for interfaces, 2022]` `[talk: Add personality, 2024]`
- **Every screen has one idea;** state the audience and benefit up front ("family members who are under 18 … send and receive money"). `[talk: Writing for interfaces, 2022]`
- **Let new people go step by step and experienced people skip** (see `patterns.md` for onboarding). `[inclusion]`
- **Intro with benefits first and no filler:** "Test Your Hearing" beats "Take a quick and simple hearing test". Each paragraph leads with the why. `[talk: Small writing changes, 2025]`
- **Permission requests:** ask at a moment that makes the reason obvious (opening the weather app and asking for location), and say what the data is for ("to show local weather and send relevant notifications"). An alert should explain concisely what data is requested and how it will be used. `[talk: Writing for interfaces, 2022]` `[talk: Writing great alerts, 2017]`
- **Write purpose strings in the same plain voice as an alert:** what, why, benefit; no jargon. `[judgment]`
- **Put the benefit in front,** as in the Apple News+ Puzzles notification "Keep your streak going by solving today's crossword." `[talk: Small writing changes, 2025]`
- **Notifications:** consider urgency and context; keep reading effort to what the person's situation allows ("8 minutes to Home" plus one useful detail). `[writing]` `[talk: Writing for interfaces, 2022]`

## 8. Naming features and labels (WWDC26)

Names shape how people understand and move through the app. Use three criteria as a guide, not a rulebook (trademark or regulation may override). `[talk: Craft clear names, 2026]`

| Criterion | Question |
|---|---|
| Belongs | Does it fit at every level and with other names in the product? |
| Sets expectations | Does it build clarity and trust about what people will find? |
| Works everywhere | Does it travel across languages, markets, platforms? |

**Rules**
- **Name for the person, not the technology.** Run a think / feel / do exercise: what should they think, feel and do? Write one idea per note, group into themes (e.g. ease, excitement, security), then test names. `[talk: Craft clear names, 2026]`
- **Test candidates in a natural sentence and say it aloud** ("Hey, check out…", "just search for…"). `[talk: Craft clear names, 2026]`
- **In money and trust contexts put clarity before brand.** Apple Cash chose "Balance" over "Spending Power" (judgmental when low) and "Current Funds" (sounds like a spreadsheet). `[talk: Craft clear names, 2026]`
- **Use a verb when the person does it:** "Enhance Dialogue" over "Isolate Vocals" (engineering term), "Clarify Speech" (half the story) and "Enhance Playback" (what, for whom?). `[talk: Craft clear names, 2026]`
- **Show what changes and for whom before the tap.** `[talk: Craft clear names, 2026]`
- **Reuse the terms the interface already uses** ("Visited Places" fits an interface that says "places"), and keep the same name for the same feature across products. `[talk: Craft clear names, 2026]`
- **Clever or branded is allowed; do the extra work to make it understood.** "Lightweight" and "Heavyweight" plans need more explanation than "Basic Access" and "All Access". "Memories" works because it speaks to emotion; "AutoMix" works because Auto + Mix explain it. `[talk: Craft clear names, 2026]`

## 9. Inclusive language

- **Use plain language, no idioms or jargon; write with localisation and VoiceOver in mind.** `[writing]`
- **Avoid gendered terms and unnecessary pronouns;** "they" and "everyone" over "he or she" and "guys". `[writing]` `[inclusion]`
- **Don't use a disability as a negative** ("insanely fast" becomes "ridiculously fast"); use people-first wording. `[inclusion]`
- **Don't assume family, name or gender structure** in labels or form fields. See `accessibility-inclusion.md`. `[inclusion]`
- **Link text and button labels must make sense to a screen reader** out of context. `[writing]`
- **Leave room for longer translations and larger text.** `[talk: Writing for interfaces, 2022]`

## 10. Before → after examples

| Before | After | Why |
|---|---|---|
| Simply enter your license plate number to quickly pay for parking. | Enter your license plate number to pay for parking. | Filler can be false for the person's situation `[talk: Small writing changes, 2025]` |
| Uh oh. We're running late. / We're sorry, your delivery driver won't make it on time. They'll be there in 10 short minutes! | Delivery delayed 10 minutes. Check the app for your driver's location. | Cut interjections, apology and repetition `[talk: Small writing changes, 2025]` |
| Enter your phone number to get reservation updates. | To get reservation updates, enter your phone number. | Lead with the why `[talk: Small writing changes, 2025]` |
| That password is too short. | Choose a password with at least 8 characters. | Tell people what to do `[writing]` |
| Invalid name. / Don't use numbers or symbols. | Use only letters for your name. | Instruct, don't scold `[writing]` |
| We're having trouble loading this content. | Unable to load content. | Avoid "we" `[writing]` |
| Your Favorites | Favorites | Possessives sparingly `[writing]` |
| Let's do it! | Send | Clear verb label `[writing]` |
| Click here | Learn more about UX Writing | Descriptive link `[writing]` |
| Confirm Cancellation / Cancel · Confirm | Cancel Platinum Subscription? / Cancel Subscription · Keep Subscription | Name the object, action-labelled buttons `[talk: Writing for interfaces, 2022]` |
| Oops! you can't do that. Error 1234567 | The billing problem and what to do ("To continue accessing your subscription, add a new payment method.") | Specific, no code `[talk: Writing for interfaces, 2022]` |
| Nothing strike your fancy? | No Saved Episodes. Save episodes you want to listen to later, and they'll show up here. | Say what appears and how `[talk: Writing for interfaces, 2022]` |
| Spending Power / Current Funds | Balance | Neutral, trusted, translates `[talk: Craft clear names, 2026]` |
| Enhance Playback | Enhance Dialogue | Says what and for whom `[talk: Craft clear names, 2026]` |
| Achieve insanely fast speeds. | Achieve ridiculously fast speeds. | Avoid disability as negative `[talk: The practice of inclusive design, 2021]` |
| Plan your vacation from A to Z. | Plan your vacation from beginning to end. | Idioms don't translate `[talk: The practice of inclusive design, 2021]` |
| You can let a subscriber post his or her recipes to your shared folder. | Subscribers can post recipes to your shared folder. | Drop needless gender `[inclusion]` |

## 11. Mistakes in generated UI copy

`[judgment]`

- Marketing superlatives and "seamless", "powerful", "effortless" in functional UI.
- "Oops!", "Whoops", "Something went wrong" with no cause or action.
- "OK / Cancel" or "Yes / No" in alerts that need action-named buttons.
- Mixed names for one thing (Alias / Handle / Username) and mixed Next / Continue.
- Title Case in some headings and sentence case in others with no rule.
- "We", "your account's" and "My" scattered without a system.
- Placeholder copy such as "Lorem ipsum" or "Feature description" shipped as final.
