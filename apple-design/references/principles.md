# Principles: how Apple thinks about design

> **Sources:** HIG `design-principles` (reintroduced 8 Jun 2026), `materials`, `layout`, `branding` (snapshot 19 Nov 2026) ·
> Talks: Principles of great design (2026), Get to know the new design system (2025), Design foundations from idea to
> interface (2025), Essential Design Principles (2017), Intentional Design (2018), The Qualities of Great Design (2018),
> Discoverable design (2021), Designing Fluid Interfaces (2018), Create UI prototypes using agents in Xcode (2026) ·
> **Live check:** `python3 scripts/hig.py get design-principles`

Use this file to frame a design before choosing components, and to settle arguments the component rules don't settle.
A screen that breaks a principle has a bigger problem than one that breaks a single component guideline.

## Contents
1. The eight principles (2026)
2. Using them: weighing, not scoring
3. The structure of the current system: content and function
4. Older Apple frameworks that still sharpen a review
5. What "Apple-like" really means
6. Apple's design process
7. Tensions and how Apple resolves them

## 1. The eight principles (2026)

Apple reintroduced eight principles in June 2026 `[design-principles]`. The older "clarity, deference, depth" trio
from the iOS 7-era HIG appears nowhere in the current HIG — don't quote it as current Apple doctrine. `[judgment]`

| Principle | Apple's idea (paraphrased) | Ask of every screen | Typical violation |
|---|---|---|---|
| **Purpose** | Make something meaningful: know what matters most to the people you serve, and make those things great | What is this screen for? Does every feature on it serve that? | Feature piles; a dashboard of everything; "while we're here" extras |
| **Agency** | Let people do things their own way: freedom to act, informed about what's happening, easy recovery | Can people explore, skip, undo, and get out? | Forced tours, modal traps, no undo, confirmations instead of undo |
| **Responsibility** | Act in people's best interest: safety, privacy, transparency about what the product does and why | Is every permission and data request explained, minimal and timed to need? | Permission prompts on launch; collecting data "just in case" |
| **Familiarity** | Build on what people know: established physical and digital patterns, applied consistently | Would someone who knows the platform know what everything does? | Custom tab bars, redefined gestures, web-isms in native apps |
| **Flexibility** | Adapt to diverse contexts and needs: devices, inputs, abilities, perspectives | Does it survive the largest text size, dark mode, a narrow window, VoiceOver, a keyboard? | Fixed layouts, colour-only meaning, touch-only controls |
| **Simplicity** | Be clear and direct: remove the unnecessary; every element earns its place. Simplicity isn't minimalism | Can anything go without loss? Is the hierarchy obvious? | Hiding everything behind one menu (that's not simple); decorative chrome |
| **Craft** | Care about every detail: visuals, animation, wording, audio; iterate; keep the product current | Spacing, alignment, copy, motion, states — is it finished? | Missing empty/error states, misaligned edges, placeholder copy |
| **Delight** | Make it human: know the emotion you want, create defining moments — but don't mistake delight for decoration | What should this feel like, and where is the one moment that shows it? | Confetti on every action; whimsy that slows the task |

Practices Apple attaches to these principles `[design-principles; talk: Principles of great design, 2026]`:
- **Every feature asks for time, attention and trust.** Choosing what to build is often choosing what to leave out.
- **Stay out of the way.** Take people straight to the task or content; guided flows must be skippable.
- **Forgiveness over interruption.** Offer undo; confirm only destructive, hard-to-reverse actions; interrupt only
  when someone is about to make a big mistake.
- **Ask for personal data at the moment it's needed, with context, and only what's needed.**
- **Keep things where people expect them.** Same action, same place, across screens (the Mac close button is always
  top-left). Metaphors must match behaviour (a trash icon means delete, nothing else).
- **Approach every platform with intention.** Same care on each platform; adapt conventions rather than porting pixels.
- **Delight is the sum of the others** — freedom to act, safety to explore, familiar metaphors, smooth transitions.

## 2. Using them: weighing, not scoring

- There's no formula, and leaning into one principle can cost another (e.g. agency through options vs simplicity).
  Name the trade-off, pick deliberately, and say why. `[design-principles]`
- Use them in order of consequence when triaging a review: Purpose → Agency/Responsibility → Familiarity/Flexibility →
  Simplicity → Craft → Delight. A delightful animation on a screen with no clear purpose is still a failed screen.
  `[judgment]`
- Turn each principle into a concrete check for the product at hand (see `review.md` for the audit lenses).

## 3. The structure of the current system: content and function

Since 2025 every Apple platform shares one structure `[materials; talk: Get to know the new design system, 2025]`:

```
┌──────────────────────────────────────────────┐
│  FUNCTIONAL LAYER  (Liquid Glass)             │  tab bars, toolbars, sidebars, floating
│  controls and navigation float above content  │  buttons, sheets, menus, popovers
├──────────────────────────────────────────────┤
│  CONTENT LAYER  (opaque, standard materials)  │  lists, text, media, cards, app background
│  content scrolls and peeks beneath the glass  │  — brand lives here
└──────────────────────────────────────────────┘
```

- **Content leads; controls float.** Glass gives controls structure without hiding content. Never use Liquid Glass in
  the content layer; use it sparingly even in the functional layer. Details: `liquid-glass.md`. `[materials]`
- **Hierarchy comes from layout and grouping, not decoration.** Remove custom bar backgrounds, borders and ornaments;
  group related controls; tint only the primary action. `[talk: Get to know the new design system, 2025]`
- **Harmony between hardware and software shapes:** nested corners are concentric with their container; standalone
  controls are capsules. `[talk: Get to know the new design system, 2025]`
- **Continuity:** design one anatomy and carry it across iPhone, iPad and Mac with the same core interactions;
  adapt layout, not behaviour. `[talk: Get to know the new design system, 2025; layout]`
- **Brand within the system:** identity goes into the content layer (colour, imagery, type in content, voice,
  defining moments); familiar components carry navigation and controls, and a restyled component keeps its
  familiar size, placement and behaviour. `[branding; talk: Communicate your brand identity on iOS, 2026]`

## 4. Older Apple frameworks that still sharpen a review

These predate the current visual system; their principles remain valid. Use them as diagnostic questions.

**Wayfinding — every screen answers four questions** `[talk: Essential Design Principles, 2017]`
Where am I? Where can I go? What's here? How do I get out?

**Feedback is a conversation** — every action gets a response: status, completion, warning or error, shown in place
where possible (inline validation as people type). `[talk: Essential Design Principles, 2017; feedback]`

**Mental models, affordance, mapping, proximity** — a control suggests what it does; put it next to what it affects;
make its movement match the change (horizontal slider for a horizontal property). `[talk: Essential Design Principles, 2017]`

**Visibility vs density** — visible options speed decisions until there are too many; progressive disclosure hides
the less-used options (the 80/20 rule is a rule of thumb), but over-hiding buries features.
`[talk: Essential Design Principles, 2017]`

**Discoverability — five fundamentals** `[talk: Discoverable design, 2021]`
1. Prioritise: the most important features are visible and reachable (a tab bar beats a hamburger menu — testing
   showed people didn't know what was inside one).
2. Use familiar words and standard symbols.
3. Hint at gestures with animation; every custom gesture is a shortcut for a visible control.
4. Organise by behaviour (what people do), not by internal structure.
5. Convey control: label feedback controls by their consequence ("Suggest" beats "Like"); explain recommendations
   and let people correct them.

**Intent — five elements** `[talk: Intentional Design, 2018]`: radical simplification, deep understanding, extreme
focus, personal character, direct communication. Name tabs as directly as possible ("Home" says nothing).

**Quality — four aspirations** `[talk: The Qualities of Great Design, 2018]`: simple, stunning, timeless, and a
positive impact on people's lives. Quality is earned through care and felt by people; it can't be claimed.

**Fluidity** — interfaces should feel like an extension of the mind: respond instantly, follow the finger, stay
interruptible, carry momentum. Details: `motion-haptics.md`. `[talk: Designing Fluid Interfaces, 2018]`

## 5. What "Apple-like" really means

"Looks like Apple" is not a style to imitate; it's the sum of many small correct decisions `[judgment]`:

| It is | It is not |
|---|---|
| System components behaving the way people expect | Re-drawn tab bars and buttons that look "cleaner" |
| Content first; quiet chrome; one tinted primary action | Gradients, glows and glass on every surface |
| Hierarchy from size, weight and position (Dynamic Type styles) | Hierarchy from colour and boxes around everything |
| Semantic colours that adapt to light, dark and increased contrast | Hard-coded hexes, especially the pre-2025 `#007AFF` |
| SF Symbols matched to text weight | Mixed icon sets, emoji as icons |
| Precise, short, consistent wording | Marketing copy inside the app |
| Responsive, interruptible, spring-based motion | Long fixed-duration fades and bounces for show |
| Accessibility designed in from the start | An accessibility pass after launch |
| Each platform treated on its own terms | One layout stretched to every screen |

apple.com marketing pages are a different surface from apps: they use cinematic scale and motion because they sell.
Don't put marketing-page drama inside a utility app, and don't make a product page as quiet as a settings screen.
See `web.md` (surface types). `[judgment]`

## 6. Apple's design process

From Apple's process talks `[talks: Design foundations from idea to interface, 2025; Iterative UI Design, 2016;
Create UI prototypes using agents in Xcode, 2026; The Qualities of Great Design, 2018]`:

1. **Define before drawing:** write the audience's goals and the app's goals; keep only features that serve both.
2. **Start from the core screen** you're sure about, then design outward.
3. **Diverge, then converge:** produce several genuinely different options for each key screen (layout, density,
   imagery, navigation), then judge them against the goals. Don't stop at the first idea.
4. **Prototype and test early with real people, in context.** Designing for yourself distracts from everyone else.
5. **Iterate:** discard what doesn't work; tune motion with live parameters, one phase at a time.
6. **Use generators for breadth, not judgment:** agents can produce variations and realistic content, but don't
   delegate critical thinking — state the edge cases and make the decisions yourself.
7. **Maintain the craft after shipping:** adopt new platform capabilities; keep the quality bar. `[design-principles]`

## 7. Tensions and how Apple resolves them

| Tension | Resolution |
|---|---|
| Familiarity vs innovation | Change a convention only for a clear, tested win; keep navigation and controls standard and innovate in content and moments. `[talks: Essential Design Principles, 2017; Intentional Design, 2018]` |
| Brand vs platform | Brand in the content layer and accent; structure and behaviour stay native; restyled components keep familiar size, placement and behaviour. `[branding; talk: Communicate your brand identity on iOS, 2026]` |
| Visibility vs density | Show the few most-used things; progressive disclosure for the rest; check the rest is still findable. `[talk: Essential Design Principles, 2017]` |
| Simplicity vs minimalism | Keep the important things close; remove only what nobody needs. Hiding everything is not simple. `[design-principles]` |
| Agency vs simplicity | Sensible defaults first; options and customisation on demand. `[judgment]` |
| Delight vs decoration | One defining moment tied to the product's purpose; everything else quiet. `[design-principles]` |
| Consistency across platforms vs platform fit | Same anatomy, data and core interactions; each platform's own navigation idiom and input. `[talk: Get to know the new design system, 2025; designing-for-*]` |
