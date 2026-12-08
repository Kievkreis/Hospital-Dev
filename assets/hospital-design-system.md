# Hospital.com design system

Draft, generated 08 Dec 2026 from the dev handoff site. The site is the reference; this file is a snapshot for tools and offline use.

## Tokens

### Primitives: Brand Blue

| Token | Value |
|---|---|
| `--blue-50` | `#eef4ff` |
| `--blue-100` | `#dde8ff` |
| `--blue-200` | `#bed2ff` |
| `--blue-300` | `#9dbefd` |
| `--blue-400` | `#5f87ff` |
| `--blue-500` | `#3c74f7` |
| `--blue-550` | `#2b6bec` |
| `--blue-600` | `#2b5af9` |
| `--blue-700` | `#254bc1` |
| `--blue-800` | `#1f358d` |
| `--blue-900` | `#1e316f` |
| `--blue-950` | `#121d42` |

### Primitives: Navy

| Token | Value |
|---|---|
| `--navy-50` | `#f2f5f8` |
| `--navy-100` | `#e2e8ef` |
| `--navy-200` | `#c7d2df` |
| `--navy-300` | `#9dafc2` |
| `--navy-400` | `#7089a3` |
| `--navy-500` | `#516b86` |
| `--navy-600` | `#3e546c` |
| `--navy-700` | `#334458` |
| `--navy-800` | `#2c3a4a` |
| `--navy-900` | `#16294a` |
| `--navy-950` | `#020a11` |

### Primitives: Coral

| Token | Value |
|---|---|
| `--coral-50` | `#fff3ef` |
| `--coral-100` | `#ffe4d9` |
| `--coral-200` | `#ffcab7` |
| `--coral-300` | `#ffa789` |
| `--coral-400` | `#ff805b` |
| `--coral-500` | `#ff6f42` |
| `--coral-600` | `#ed4820` |
| `--coral-700` | `#c73818` |
| `--coral-800` | `#9e301a` |
| `--coral-900` | `#7f2c1c` |
| `--coral-950` | `#451309` |

### Primitives: Green

| Token | Value |
|---|---|
| `--green-50` | `#eef8f3` |
| `--green-100` | `#ddefe5` |
| `--green-200` | `#bfe6d3` |
| `--green-300` | `#8ed1b4` |
| `--green-400` | `#58b791` |
| `--green-500` | `#249875` |
| `--green-600` | `#197e62` |
| `--green-700` | `#11664e` |
| `--green-800` | `#0d5142` |
| `--green-900` | `#093c35` |

### Primitives: Orange

| Token | Value |
|---|---|
| `--orange-50` | `#fff5e9` |
| `--orange-100` | `#ffe9ca` |
| `--orange-200` | `#ffd7a3` |
| `--orange-300` | `#ffbb72` |
| `--orange-400` | `#ffa447` |
| `--orange-500` | `#f58a24` |
| `--orange-600` | `#cb6816` |
| `--orange-700` | `#9b4a0b` |
| `--orange-800` | `#783a10` |
| `--orange-900` | `#552b14` |

### Primitives: Red

| Token | Value |
|---|---|
| `--red-50` | `#fff1f3` |
| `--red-100` | `#fce0e5` |
| `--red-200` | `#f7c2cb` |
| `--red-300` | `#ee98a8` |
| `--red-400` | `#e87086` |
| `--red-500` | `#de4c64` |
| `--red-600` | `#c03550` |
| `--red-700` | `#a32640` |
| `--red-800` | `#7d2037` |
| `--red-900` | `#551a2b` |

### Primitives: Neutral and alpha

| Token | Value |
|---|---|
| `--white` | `#ffffff` |
| `--neutral-50` | `#f7f7f7` |
| `--white-10` | `rgb(255 255 255 / 0.10)` |
| `--white-20` | `rgb(255 255 255 / 0.20)` |
| `--white-50` | `rgb(255 255 255 / 0.50)` |
| `--white-55` | `rgb(255 255 255 / 0.55)` |

### Semantic: surface

| Token | Value |
|---|---|
| `--color-surface-page` | `var(--white)` |
| `--color-surface-subtle` | `var(--neutral-50)` |
| `--color-surface-tinted` | `var(--blue-50)` |
| `--color-surface-brand` | `var(--blue-600)` |
| `--color-surface-brand-strong` | `var(--blue-700)` |
| `--color-surface-translucent` | `var(--white-10)` |

### Semantic: text and icon

| Token | Value |
|---|---|
| `--color-text-primary` | `var(--navy-900)` |
| `--color-text-heading` | `var(--navy-700)` |
| `--color-text-secondary` | `var(--navy-600)` |
| `--color-text-muted` | `var(--navy-500)` |
| `--color-text-subtle` | `var(--navy-400)` |
| `--color-text-placeholder` | `var(--navy-300)` |
| `--color-text-brand` | `var(--blue-600)` |
| `--color-text-accent` | `var(--blue-550)` |
| `--color-text-inverse` | `var(--white)` |
| `--color-icon-default` | `var(--navy-600)` |

### Semantic: border

| Token | Value |
|---|---|
| `--color-border-default` | `var(--navy-200)` |
| `--color-border-subtle` | `var(--navy-100)` |
| `--color-border-focus` | `var(--blue-550)` |
| `--color-border-inverse` | `var(--white-20)` |

### Semantic: action

| Token | Value |
|---|---|
| `--color-action-primary-bg-default` | `var(--blue-600)` |
| `--color-action-primary-bg-hover` | `var(--blue-700)` |
| `--color-action-primary-bg-pressed` | `var(--blue-800)` |
| `--color-action-primary-content` | `var(--white)` |
| `--color-action-secondary-bg-hover` | `var(--blue-50)` |
| `--color-action-secondary-bg-pressed` | `var(--blue-100)` |
| `--color-action-secondary-content` | `var(--blue-600)` |
| `--color-action-secondary-border` | `var(--blue-600)` |
| `--color-action-ghost-bg-hover` | `var(--navy-50)` |
| `--color-action-ghost-bg-pressed` | `var(--navy-100)` |
| `--color-action-ghost-content` | `var(--navy-900)` |
| `--color-action-neutral-bg-default` | `var(--neutral-50)` |
| `--color-action-neutral-bg-hover` | `var(--navy-100)` |
| `--color-action-neutral-bg-pressed` | `var(--navy-200)` |
| `--color-action-neutral-content` | `var(--navy-600)` |
| `--color-action-inverse-bg-hover` | `var(--white-10)` |
| `--color-action-inverse-bg-pressed` | `var(--white-20)` |
| `--color-action-inverse-content` | `var(--white)` |
| `--color-action-inverse-border` | `var(--white-55)` |
| `--color-action-disabled-bg` | `var(--navy-100)` |
| `--color-action-disabled-content` | `var(--navy-400)` |
| `--color-action-disabled-border` | `var(--navy-200)` |
| `--color-action-disabled-inverse-content` | `var(--white-50)` |
| `--color-action-disabled-inverse-border` | `var(--white-20)` |

### Semantic: status

| Token | Value |
|---|---|
| `--color-status-success-bg` | `var(--green-50)` |
| `--color-status-success-border` | `var(--green-200)` |
| `--color-status-success-content` | `var(--green-700)` |
| `--color-status-success-accent` | `var(--green-500)` |
| `--color-status-warning-bg` | `var(--orange-50)` |
| `--color-status-warning-border` | `var(--orange-200)` |
| `--color-status-warning-content` | `var(--orange-700)` |
| `--color-status-warning-accent` | `var(--orange-500)` |
| `--color-status-error-bg` | `var(--red-50)` |
| `--color-status-error-border` | `var(--red-200)` |
| `--color-status-error-content` | `var(--red-700)` |
| `--color-status-error-accent` | `var(--red-500)` |

### Spacing (4px base)

| Token | Value |
|---|---|
| `--space-0` | `0` |
| `--space-px` | `1px` |
| `--space-2` | `2px` |
| `--space-4` | `4px` |
| `--space-8` | `8px` |
| `--space-12` | `12px` |
| `--space-16` | `16px` |
| `--space-20` | `20px` |
| `--space-24` | `24px` |
| `--space-32` | `32px` |
| `--space-40` | `40px` |
| `--space-48` | `48px` |
| `--space-56` | `56px` |
| `--space-64` | `64px` |
| `--space-72` | `72px` |
| `--space-80` | `80px` |
| `--space-120` | `120px` |

### Radius

| Token | Value |
|---|---|
| `--radius-2` | `2px` |
| `--radius-4` | `4px` |
| `--radius-8` | `8px` |
| `--radius-12` | `12px` |
| `--radius-16` | `16px` |
| `--radius-20` | `20px` |
| `--radius-24` | `24px` |
| `--radius-full` | `9999px` |

### Elevation

| Token | Value |
|---|---|
| `--shadow-default` | `0 1px 32px rgb(128 128 128 / 0.30)` |
| `--shadow-light` | `0 1px 2px rgb(16 21 31 / 0.04)` |

### Gradients

| Token | Value |
|---|---|
| `--gradient-brand-flow` | `linear-gradient(90deg, #2b5af9, #79acfb)` |
| `--gradient-digital-depth` | `linear-gradient(90deg, #020a11, #16294a 55%, #2b5af9)` |
| `--gradient-human-signal` | `linear-gradient(90deg, #2b5af9, #ff6f42)` |
| `--gradient-calm-light` | `linear-gradient(90deg, #ffffff, #e3eefa 55%, #79acfb)` |

### Type

| Token | Value |
|---|---|
| `--font-sans` | `"Aspekta", system-ui, -apple-system, "Segoe UI", sans-serif` |
| `--font-mono` | `"Space Mono", ui-monospace, "SFMono-Regular", Menlo, monospace` |

### Text styles (desktop)

| Style | Font | Weight | Size / line height | Tracking |
|---|---|---|---|---|
| h1 | Aspekta | 250 | 48 / 52 | -0.5px |
| h2 | Aspekta | 250 | 32 / 36 | -0.5px |
| h3 | Aspekta | 350 | 24 / 32 | 0 |
| h4 | Aspekta | 500 | 16 / 24 | 0 |
| body-1 | Aspekta | 400 | 16 / 24 | 0 |
| body-2 | Aspekta | 400 | 14 / 18 | 0 |
| caption | Aspekta | 400 | 12 / 16 | 0 |
| mono | Space Mono | 400 | 12 / 16 | 1px, uppercase |
| mono-large | Space Mono | 400 | 16 / 20 | 1px, uppercase |
| number | Aspekta | 400 | 56 / 56 | 0 |

## Sections

### Colour

Six primitive ramps feed a set of semantic tokens. Components use the semantic tokens only, so a ramp can change without touching a component. Select any swatch or token to copy its CSS variable. Brand Blue has one extra step, 550, used only for focus rings and accents.

### Typography

Aspekta carries all reading text and headings. Space Mono is only for short uppercase labels and metadata, never for sentences.

- **Button and link label:** Aspekta 400, 14 / 20

### Spacing, radius, elevation

Spacing runs on a 4px base. Controls are fully rounded, menus and cards use 16 to 24.

### Logo

The blue horizontal lockup is the default. Use the mark alone where space is tight, and the reversed versions on Brand Blue.

- **Blue:** #2B5AF9
- **".com":** #637A93
- **In the header:** 28px high

### Icons

The interface uses Lucide icons, drawn at 24px with a 1.5px round stroke and shown at 16, 18 or 20px. These are the ones used on the screens so far. Select an icon to copy its name.

- **Default colour:** --color-icon-default
- **In buttons:** 18px
- **In icon buttons:** 20px

> **Fix in Figma: Specialty icons are not finished.** Only six specialty icons exist, they have no names in Figma (the names here are placeholders), and two of them use a different blue. The full set still has to be drawn.

### Buttons

One size. Primary for the main action of a view, Secondary next to it, Ghost for low-emphasis actions, Inverse on Brand Blue. Leading and trailing icons are optional.

- **Height:** 44px
- **Padding:** 12 / 20
- **Icon:** 18px, 8px gap
- **Radius:** full
- **Label:** Aspekta 400, 14 / 20
- **Focus:** 2px ring, --color-border-focus, 2px offset

### Icon buttons

For search submit, voice input and compact actions. Every icon button needs an accessible name.

- **Size:** 44 × 44px
- **Carousel arrow:** 40 × 40px, white, 20px chevron, 12px between the pair; disabled at the first and last slide
- **Icon:** 20px
- **Radius:** full

### Links

Text links for moving to another page. Navigation links sit in the header and its menu. A disabled link stays visible but cannot be followed.

### Breadcrumb

Shows where a page sits and gives a way back. The last item is the current page and is not a link.

- **Text:** 12 / 16. Links --navy-900, current page at 40%
- **Separator:** 12px chevron, 4px gap
- **Hover:** --color-text-brand, underlined

### Tags and labels

Tags are selectable filter chips. The section label is a small uppercase marker above a section heading.

- **Tag:** 32px high, padding 8 / 12, radius full, 12 / 16
- **Section label:** padding 4 / 12, radius 4, Space Mono 12 / 16

### Status and badges

Status pills describe the state of a profile, an appointment or a request. Use the colour together with the word, never colour alone.

- **Status:** 24px high, radius full, 12 / 16, tokens --color-status-*
- **Dot:** 8px
- **Count:** 20px high
- **Verified:** 16px icon in both states. Verified is filled --blue-600, not verified is a --navy-300 outline

> **To decide: Status names.** The profile, appointment and billing labels are our wording from the provider portal draft. The final list of states and their names depends on the product decisions that are still open.

### Tooltip and toast

A tooltip names an icon-only control when someone points at it or reaches it with the keyboard. A toast confirms something that just happened and goes away by itself.

- **Tooltip:** --navy-900, white 12 / 16, padding 6 / 10, radius 8, 8px above the control. Appears after 0.3s
- **Toast:** white, radius 16, padding 12 / 16, --shadow-default, 14 / 20, 24px icon circle. Bottom right on desktop, bottom centre on mobile
- **Kinds:** success green, neutral blue, error red
- **Timing:** stays 4 seconds, or until dismissed. Errors stay until dismissed

> **To decide: New.** Neither is in Figma yet. Both are my proposal from our colours and radii.

### Avatar

A person or a clinic, as a photo or as initials when there is no photo.

- **Sizes:** 72, 56, 44, 32, 20
- **Shape:** circle for accounts and chat; rounded (radius 16 at 72, 12 at 56) on cards
- **Initials:** --blue-50 fill, --blue-600 text

### Date slot

One day in a booking row. Used in the provider card and the date picker.

- **Size:** 84 x 44, radius 12, padding 4 / 8
- **Text:** Day 12 / 16 --navy-500, date 14 / 18 --navy-900
- **Hover:** --blue-50 fill, --blue-600 border

### Rating

A score with a star. Outline star at small sizes; filled on a clinic photo and for the stars someone has chosen.

- **Star:** 12 px, outline, --orange-500
- **Text:** caption 12 / 16
- **Rating input:** 24 px stars. Chosen stars fill one after another, the clicked one bursts

### Pagination dots

Position in a carousel. The current dot is wider.

- **Dot:** 8 × 8px, current 20 × 8px, 12px gap

### Pagination

Moves between pages of results. Click a number or an arrow to try it.

- **Item:** 40px circle, 14 / 22, 8px gap
- **Current:** --blue-500 fill, white text
- **Hover:** --navy-50 fill
- **Arrows:** disabled on the first and last page

### Checkbox, radio, switch

Checkbox for several choices, radio for one of a set, switch for a setting that applies immediately.

- **Checkbox, radio:** 20 × 20px, checkbox radius 6
- **Switch:** 36 × 20px, 16px knob. The knob stretches toward where it is going and lands with a small bounce
- **Label:** 14 / 20, 8px gap
- **Track:** 44 high, 4px padding, radius full, --navy-50
- **Option:** 36 high, 14 / 20, 20px side padding; selected sits on a white pill with --shadow-light
- **Disabled option:** --navy-300 text, no hover, cannot be chosen. Used when a provider does not offer video or in-person visits

### Tabs

Switch between views of the same content. Two kinds: the segmented control for two or three short options, and country tabs with a flag on the Global care pages.

- **Country tab:** 40px high, radius full, padding 0 / 16, label 14 / 20, flag 20 x 15, 8px gap
- **Selected:** --blue-50 fill, --blue-600 border and text. Hover: darker border
- **Segmented:** see Checkbox, radio, switch

> **To decide: Different from Figma.** The Figma country tab is 56px high with a 16px medium label and a blue line below. Here it follows our tags and dropdowns: smaller text, pill shape, no line. The Figma component should be updated to match once you approve this.

### Text fields

Label above, fully rounded field. Helper or error text sits under the field.

- **Field:** 40px high, radius full, 16px side padding
- **Label:** 14 / 18, --color-text-heading
- **Border:** --color-border-subtle, focus --color-border-focus
- **Code cell:** 52 × 60px, radius 16
- **Text area:** radius 16, padding 12 / 16, at least 96px high, 14 / 20. Same borders and states as the text field

> **To decide: New.** The text area is not in Figma yet.

### Steps

Shows where someone is in a short process, such as verifying a provider profile. Use Back and Next to try it.

- **Step:** 32px circle. Done and current: --blue-600 with white text. To do: white with a --navy-200 border
- **Track:** 4px, --navy-100, filled part --blue-600
- **Finished:** all steps turn green with a tick
- **Labels:** 14 / 20, current --navy-900, others --navy-500

### Search

The main AI search field on the homepage and in the header.

- **Height:** 64px
- **Padding:** 8, 24 on the left
- **Text:** 16 / 24
- **Shadow:** --shadow-default

> **To decide: Suggestions and placeholder colour.** Search suggestions while typing are drafted on the Provider portal page of the Figma file and are not part of this component yet. The placeholder in Figma is Navy 400, which is below the contrast minimum on white, so this page uses Navy 500.

### Dropdown

Filter triggers above search results: specialty, location, insurance.

- **Trigger:** 36px high, padding 8 / 16, radius full
- **Menu:** 300px wide, padding 8, radius 16
- **Item:** 44px high, padding 12, radius 8, 4px gap between items
- **Row:** 12px gap, wraps on small screens
- **Reuses:** dropdown, switch

### Date and time picker

A month to pick a day from, then the times for that day. Days with no free time cannot be chosen. Click to try it.

- **Panel:** 328 wide, padding 16, radius 20, 1px --color-border-subtle
- **Day:** 40px circle, 14 / 20. Today has a --blue-600 ring, the chosen day is filled --blue-600, unavailable days are --navy-300
- **Times:** the time slot from the provider card, three in a row

> **To decide: New.** Figma has no calendar; the "Any day" filter and "More" on the provider card need one. This is my proposal, built from the date slot colours.

### Cards

Cards, from the smallest up to the full provider card. The parts they share, the date slot and the rating, are higher on the page. They are assembled from parts already on this page: tags, links, the verified mark, the save button with its burst, buttons and the rating.

- **Question:** 24 / 32, weight 350, padding 24 above and below, 24px plus icon
- **Answer:** body 16 / 24, --color-text-muted
- **Line:** 1px --navy-100; the open item has a --blue-600 line
- **Open:** the plus turns into a cross and the answer slides open
- **Card:** 288 wide, padding 8, photo 16 : 10, radius 16
- **Rating chip:** filled star, --orange-500
- **No photo:** the last card: --blue-50 panel with the building icon. Rating and save stay in place
- **Card:** 417 wide, padding 12 / 14, 8px gap, radius 14
- **Avatar:** 42px circle, photo or initials on --blue-50
- **Button:** small primary, "Book online"
- **Reuses:** verified, tag, rating, save button
- **Card:** Desktop 584 wide, tablet 468, mobile 350. Radius 20 (16 on mobile), padding 12, 1px --color-border-subtle
- **Photo:** 125 x 125, radius 16. Mobile 64, radius 12. Tile 72, radius 16, or initials on --blue-50
- **Text:** Name 16 / 24. Every detail row is 12 / 16 with a 12px icon and a 6px gap, so the rating star sits in the same column as the other icons
- **Slots:** Date slot 44 high, time slot 36 high, 12px gap, six in a row, five on tablet. On mobile the days are one row that scrolls sideways
- **Reuses:** date slot, rating, tag, link, verified, save button, segmented control, primary button
- **Card:** 800 wide, padding 40, 32px gap, --blue-50 at 50%, square corners
- **Quote:** 32 / 36, weight 250, --navy-700. Quote mark 64px, --blue-500
- **Author:** 48px round photo, name 16 / 21 weight 500, role 14 / 18 --color-text-muted
- **Controls:** counter in Space Mono 12; 48px round arrows, previous light grey, next --navy-900
- **Card:** 288 wide, padding 20, 12px gap, radius 20, 1px --navy-200
- **Logo area:** 64 high, logo up to 180 × 40, centred. Without a logo: --blue-50, radius 12, name 12 / 16
- **Name:** 16 / 24
- **Link:** 12 / 16, --blue-600, underlined
- **Hover:** border --blue-600
- **Card:** 384 wide, radius 32, padding 24, 24px gap. Cards in a row are the same height; the button sits at the bottom
- **Price:** 40 / 52, --blue-600 on the highlighted plan
- **Features:** 16 / 24, 20px mark: tick on --blue-50 when included, dash on grey when not
- **Label:** Space Mono 12, --navy-900 fill, radius 4

> **To decide: Sample content.** The first review is the one on the Figma screen; the other two are placeholders until the client sends real reviews. The fade between reviews is my proposal.

> **To decide: Insurer logos.** These logos are examples. The final list and permission to use each logo come from the client.

> **To decide: Card details.** The provider and treatment cards follow the Figma components. The clinic card follows the Mexico page. Still to add: the wide card on the provider profile. Clinic photos here are city placeholders, and names, prices and reviews are sample content.

### Map

The map beside search results and saved lists, and the smaller one on a profile. Click a pin to choose it; the card shows who it is.

- **Map:** radius 20, 1px --color-border-subtle. 584 x 566 beside results
- **Pin:** 28 x 36, --blue-600 with a white dot. Hover: a little larger. Selected: --navy-900, larger, on top of the others
- **Controls:** white, --shadow-default; zoom is one 40px-wide pill, the full-map button a 40px circle. 12px from the edge
- **Map card:** appears for the selected pin, bottom left, 12px from the edges. 320 wide, radius 20, padding 12, 12px gap. Photo 56, radius 12. Close button top right. Reuses verified, rating, secondary and primary buttons
- **Photo crop:** square, taken from the top of the picture so the face is never cut. This is the rule for every provider photo
- **Location row:** radius 12, padding 12 / 16, 1px --color-border-subtle, name 14 / 20, address 12 / 16. Selected: --blue-600 border, --blue-50 fill
- **Default:** the first location. One location: no list, only the address under the map
- **Get directions:** opens Google Maps for the chosen location in a new tab

> **To decide: New.** The map picture here is a drawn placeholder, not the real map tiles. The selected pin, the map card, the round controls and the list of locations are my proposal; they answer the developer comments about pin clicks and doctors with several locations, and are not in the approved Figma screens yet.

### Empty state

Shown where a list has nothing in it yet. It says what belongs here and gives one way to start.

- **Layout:** centred, 16px gap, padding 64 / 40, text up to 440 wide
- **Icon:** shows what is missing (a doctor, a clinic, a search, a chat). 24px in a 64px --blue-50 circle, --blue-600
- **Text:** title H3 24 / 32, body 16 / 24 --color-text-muted
- **Action:** one primary button; a second, secondary one only when there is a real alternative
- **Where:** saved doctors and clinics, search with no results (the map stays), recent chats
- **In Figma:** UI Screens, 07 · Bookmarks: "Saved doctors · empty" and "Saved clinics · empty"

### Account controls and menus

The small parts the header is built from. Desktop shows three items. On tablet the control is compact, only the account icon, and the rest is in the account menu. On mobile everything is in the menu behind the burger.

- **Menu:** 300px wide, padding 12, 4px gap, radius 20, --shadow-default
- **Item:** 48px high, padding 12, radius 12, 16 / 24, 20px icon, hover --color-surface-tinted
- **Switch:** the arrows change between accounts (personal, clinic) without signing out

### Header

A floating pill at the top of every page. Signed out it holds Sign in and Search with AI. Signed in, the bar keeps only Search with AI, and the account controls stand outside the bar, on the right.

- **Desktop bar:** 76px high, padding 16 / 24, radius full, --color-surface-subtle (white on a grey page)
- **Tablet bar:** 944 x 64, padding 0 / 24, no "More". Signed in: one account icon in the bar
- **Mobile bar:** 350 x 64, padding 0 / 16 / 0 / 24, 32px mark, 44px menu button
- **Mobile menu:** opens under the bar: 350 wide, padding 24, radius 20. Links 20 / 28. Signed in it adds the account, Saved providers, My appointments and Sign out; signed out a Sign in button. "More" opens in place
- **Logo:** 28px high
- **Links:** 14 / 20, 32px gap, hover --color-text-brand
- **Account controls:** desktop: three items, outside the bar, 24px to its right. Tablet: compact, the account icon only. Mobile: everything is in the menu

> **To decide: Header details.** The island now holds My appointments, notifications with a count, and the account. Saved providers moves into the account menu, as agreed for the compact navigation. Still open: whether "More" in the mobile menu opens in place as shown here (my proposal), a hover state for the island buttons and the avatar, and which of the two Header components in Figma is final (one has "More", the other does not, and the signed-in variant shows the wordmark without the mark).

### Footer

Brand Blue, full width. Four link columns on desktop and tablet, two by two on mobile. The desktop and tablet previews are scaled down to fit.

- **Padding:** desktop 72 / 120, tablet 48 / 40, mobile 32 / 20
- **Columns:** desktop: brand plus four. Tablet: brand and socials on top, four below. Mobile: two by two
- **Text:** 14 / 20, white at 70%, headings white
- **Social button:** 40px, white at 20%, 18px icon
- **Divider:** white at 20%

> **Fix in Figma: Footer links.** Insurance plans (For patients) and Blog (Company) were added here for the new pages. The Figma footer still has the old lists.

### My appointments

The patient's own page for visits, outside the AI chat. It opens from the calendar icon in the account controls and from "My appointments" in the mobile menu. Built only from parts above. Switch the tabs to see each list.

- **Tabs:** Upcoming, Requests, Past, each with a count. Segmented control
- **Row:** card with padding 12, radius 20: date block, 56px photo, name, specialty, time and place, status, actions
- **Statuses:** Confirmed, Requested, New time, Completed, Cancelled
- **Actions:** Confirmed: directions or join video, reschedule, cancel. New time: accept, choose another, decline. Requested: cancel request. Past: book again, leave a review
- **Empty:** the empty state with "Find a doctor"
- **Mobile:** the row stacks: date and status on top, actions full width below

> **To decide: New page.** Modelled on how Zocdoc shows appointments, with our two flows (request and booked slot). Not in the approved Figma screens yet; the Figma draft sits inside the chat layout. Open points: whether Requests is its own tab or mixed into Upcoming, and whether cancelling needs a reason.

### Dialog and file upload

A dialog sits over the page for one focused task. This one changes the profile photo and holds the upload area.

- **Dialog:** 560 wide (960 for settings), radius 24, padding 32, 24px gap, title 24 / 24 weight 500, 32px close button
- **Behind it:** the page is dimmed
- **Upload area:** radius 16, padding 40, --blue-50 fill, --navy-100 border; --blue-600 dashed border while a file is over it
- **File row:** 320 wide, radius 12, padding 12, 32px icon circle, name 14 / 20, detail 12 / 16, 4px progress bar
- **Close:** the cross, Cancel, the Esc key, or a click outside

> **To decide: States not drawn in Figma yet.** The dimmed background, the dragged-over state, upload progress, an uploaded file and an upload error are not on the approved screens. All of them here are my proposal.

### AI chat

The parts of a conversation with the assistant: the two message types and the field for asking.

- **Your message:** --blue-50 bubble, radius 16, padding 16, sender 14 / 20 --blue-600, text 16 / 24
- **Assistant:** no bubble, same text styles
- **Field:** 56px high, radius full, padding 12, 32px buttons. Send is disabled until there is text

> **To decide: Differences from Figma.** The Figma field has a third button on the left with a gradient outline; I left it out because its purpose is not labelled. The disabled send state and the focus border are my proposal. The chat sidebar and its list items are in Figma and are not added here yet.

### Floating assistant button

Optional. A small round button in the bottom right corner that reopens the AI assistant after its panel has been hidden. It can be left out of the first release.

- **Button:** 40px circle, --blue-600, white 16px icon, --shadow-default
- **Place:** fixed, 24px from the right and bottom edges, above page content
- **Hover:** darker fill, grows slightly

> **To decide: Optional part.** In Figma it appears on one screen only (the homepage with the assistant hidden). The hover and the new-reply count are my proposal.

### Motion

How things move across the product. The rules are here; the list of places and the exact values are folded away below.

- **Motion answers an action:** A control moves because someone clicked, pointed or typed, or because something arrived (a new message). Controls do not move to decorate.
- **Springs for position, easing for fades:** Anything that slides, stretches or pops uses a spring, so it settles naturally. Colour and opacity changes use --ease-out.
- **Short:** Three lengths: --dur-fast 0.2s for colour and small changes, --dur-base 0.35s for most moves, --dur-slow 0.5s for a pop that needs to be seen.
- **One after another:** When several parts change, they go in order, 45ms apart, not all at once.
- **Reduced motion:** If the device asks for less motion, every item below becomes a plain change with no movement.
- **Follow the pointer:** stiffness 900, damping 50. No overshoot
- **Settle on a value:** stiffness 280, damping 22. One small overshoot
- **Stretchy highlight:** leading edge 640 / 38, trailing edge 170 / 17
- **Pop on select:** stiffness 520, damping 16
- **CSS easing:** --ease-out for fades and slides, --ease-spring for a small bounce

### Skeleton

Loading placeholders. They take the shape of the content that is coming, so the page does not jump when it arrives.

- **Fill:** --navy-100 with a lighter band that moves left to right, 1.4s. With reduced motion it stays still
- **Shape:** same size and radius as the part it stands for
- **Use:** search results, saved lists, profile sections. Not for buttons the user is waiting on; those use the button loading state

> **To decide: New section.** Skeletons are not in the Figma file yet. These follow the card sizes above; say if you want a different look before they go to Figma.

## Files

- `assets/tokens.css`: all tokens as CSS custom properties
- `assets/components.css`: component styles
- Icons: Lucide, 1.5px stroke; pack in `assets/hospital-icons.zip`
- Logos: `assets/hospital-logos.zip`
- Fonts: `assets/hospital-fonts.zip` (Aspekta 250, 350, 400, 500; Space Mono 400)
