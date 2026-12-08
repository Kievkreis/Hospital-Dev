# Hospital.com DESIGN.md

Generated 08 Dec 2026 from the dev handoff site (https://hospital-dev-orpin.vercel.app). If this file and the site disagree, the site wins.

## How to use this

- Build from `assets/tokens.css` and `assets/components.css`. Components use semantic tokens (`--color-*`), never the raw ramps.
- Design widths: desktop 1440 (content 1200), tablet 1024 (content 944), phone 390 (content 350).
- Spacing is on a 4px base. Cards: radius 20, 1px `--color-border-subtle`. Controls are fully rounded.
- Type: Aspekta for everything; Space Mono only for short uppercase labels.
- Every interactive part has default, hover, focus, pressed and disabled states on the site; copy them from there, including motion.
- Icons: Lucide, 1.5px stroke. Sample places are in Toronto.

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

## Components

### Colour

Six primitive ramps feed a set of semantic tokens. Components use the semantic tokens only, so a ramp can change without touching a component. Select any swatch or token to copy its CSS variable. Brand Blue has one extra step, 550, used only for focus rings and accents.

Live example: `design-system.html#colour`

- Part: Primitive ramps
- Part: Semantic tokens
- Part: Gradients

### Typography

Aspekta carries all reading text and headings. Space Mono is only for short uppercase labels and metadata, never for sentences.

Live example: `design-system.html#typography`

- Part: Headings by screen size
- **Button and link label:** Aspekta 400, 14 / 20

### Spacing, radius, elevation

Spacing runs on a 4px base. Controls are fully rounded, menus and cards use 16 to 24.

Live example: `design-system.html#spacing`

- Part: Spacing
- Part: Radius
- Part: Elevation

### Logo

The blue horizontal lockup is the default. Use the mark alone where space is tight, and the reversed versions on Brand Blue.

Live example: `design-system.html#logo`

- **Blue:** #2B5AF9
- **".com":** #637A93
- **In the header:** 28px high

### Icons

The interface uses Lucide icons, drawn at 24px with a 1.5px round stroke and shown at 16, 18 or 20px. These are the ones used on the screens so far. Select an icon to copy its name.

Live example: `design-system.html#icons`

Classes: `.h-btn`, `.h-btn--secondary`

- Part: Country flags
- Part: Specialty icons
- **Default colour:** --color-icon-default
- **In buttons:** 18px
- **In icon buttons:** 20px

### Account controls and menus

The small parts the header is built from. Desktop shows three items. On tablet the control is compact, only the account icon, and the rest is in the account menu. On mobile everything is in the menu behind the burger.

Live example: `design-system.html#account`

Classes: `.h-accountmenu`, `.h-accountmenu__id`, `.h-accountmenu__item`, `.h-accountmenu__switch`, `.h-avatar`, `.h-btn`, `.h-btn--secondary`, `.h-count`, `.h-count--alert`, `.h-navmenu`, `.m-bell`, `.m-bell__body`, `.m-bell__clapper`, `.m-bell__wl`, `.m-bell__wr`, `.m-island`, `.m-island--light`, `.m-island__pill`

- Part: Account controls
- Part: Account menu
- Part: "More" menu
- **Menu:** 300px wide, padding 12, 4px gap, radius 20, --shadow-default
- **Item:** 48px high, padding 12, radius 12, 16 / 24, 20px icon, hover --color-surface-tinted
- **Switch:** the arrows change between accounts (personal, clinic) without signing out

### Header

A floating pill at the top of every page. Signed out it holds Sign in and Search with AI. Signed in, the bar keeps only Search with AI, and the account controls stand outside the bar, on the right.

Live example: `design-system.html#header`

Classes: `.h-av`, `.h-av--40`, `.h-btn`, `.h-btn--primary`, `.h-btn--secondary`, `.h-count`, `.h-count--alert`, `.h-header`, `.h-header--mobile`, `.h-header--on-white`, `.h-header--tablet`, `.h-header__actions`, `.h-header__logo`, `.h-header__mark`, `.h-header__menu`, `.h-header__nav`, `.h-headerrow`, `.h-headerrow--tablet`, `.h-icon`, `.h-iconbtn`, `.h-iconbtn--ghost`, `.h-iconbtn--primary`, `.h-mmenu`, `.h-mmenu__acct`, `.h-mmenu__id`, `.h-mmenu__panel`, `.h-mmenu__sub`, `.h-navlink`, `.h-navmore`, `.h-navmore__menu`, `.h-seg`, `.h-seg--light`, `.h-seg__pill`, `.m-island`, `.m-island--light`, `.m-island__pill`

- **Desktop bar:** 76px high, padding 16 / 24, radius full, --color-surface-subtle (white on a grey page)
- **Tablet bar:** 944 x 64, padding 0 / 24, no "More". Signed in: bar 776 wide, then the three account controls, 12px gap
- **Mobile bar:** 350 x 64, padding 0 / 8 / 0 / 24, 32px mark, 44px menu button
- **Mobile menu:** opens under the bar: 350 wide, padding 24, radius 20. Links 20 / 28. Signed in it adds the account, Saved providers, My appointments and Sign out; signed out a Sign in button. "More" opens in place
- **Logo:** 28px high
- **Links:** 14 / 20, 32px gap, hover --color-text-brand
- **Account controls:** desktop: three items, outside the bar, 24px to its right. Tablet: compact, the account icon only. Mobile: everything is in the menu

### Footer

Brand Blue, full width. Four link columns on desktop and tablet, two by two on mobile. The desktop and tablet previews are scaled down to fit.

Live example: `design-system.html#footer`

Classes: `.h-footer`, `.h-footer--mobile`, `.h-footer--tablet`, `.h-footer__bottom`, `.h-footer__brand`, `.h-footer__socials`, `.h-footer__top`, `.h-seg`, `.h-seg--light`, `.h-seg__pill`

- Part: For patients
- Part: For providers
- Part: Company
- Part: Legal
- Part: For patients
- Part: For providers
- Part: Company
- Part: Legal
- Part: For patients
- Part: For providers
- Part: Company
- Part: Legal
- **Padding:** desktop 72 / 120, tablet 48 / 40, mobile 32 / 20
- **Columns:** desktop: brand plus four. Tablet: brand and socials on top, four below. Mobile: two by two
- **Text:** 14 / 20, white at 70%, headings white
- **Social button:** 40px, white at 20%, 18px icon
- **Divider:** white at 20%

### Buttons

One size. Primary for the main action of a view, Secondary next to it, Ghost for low-emphasis actions, Inverse on Brand Blue. Leading and trailing icons are optional.

Live example: `design-system.html#buttons`

Classes: `.h-btn`, `.h-btn--ghost`, `.h-btn--primary`, `.h-btn--secondary`

- **Height:** 44px
- **Padding:** 12 / 20
- **Icon:** 18px, 8px gap
- **Radius:** full
- **Label:** Aspekta 400, 14 / 20
- **Focus:** 2px ring, --color-border-focus, 2px offset

### Icon buttons

For search submit, voice input and compact actions. Every icon button needs an accessible name.

Live example: `design-system.html#icon-buttons`

Classes: `.h-arrow`, `.h-btn`, `.h-btn--secondary`, `.h-btn--sm`, `.h-iconbtn`, `.h-iconbtn--neutral`, `.m-save`, `.m-save__burst`, `.m-save__label`

- Part: Carousel arrows
- Part: Save a provider
- **Size:** 44 × 44px
- **Carousel arrow:** 40 × 40px, white, 20px chevron, 12px between the pair; disabled at the first and last slide
- **Icon:** 20px
- **Radius:** full

### Links

Text links for moving to another page. Navigation links sit in the header and its menu. A disabled link stays visible but cannot be followed.

Live example: `design-system.html#links`

Classes: `.h-link`, `.h-link--inverse`, `.h-navlink`


### Breadcrumb

Shows where a page sits and gives a way back. The last item is the current page and is not a link.

Live example: `design-system.html#breadcrumb`

Classes: `.h-crumbs`

- **Text:** 12 / 16. Links --navy-900, current page at 40%
- **Separator:** 12px chevron, 4px gap
- **Hover:** --color-text-brand, underlined

### Tags and labels

Tags are selectable filter chips. The section label is a small uppercase marker above a section heading.

Live example: `design-system.html#tags`

Classes: `.h-label`, `.h-label--inverse`, `.h-tag`

- **Tag:** 32px high, padding 8 / 12, radius full, 12 / 16
- **Section label:** padding 4 / 12, radius 4, Space Mono 12 / 16

### Status and badges

Status pills describe the state of a profile, an appointment or a request. Use the colour together with the word, never colour alone.

Live example: `design-system.html#status`

Classes: `.h-count`, `.h-count--alert`, `.h-count--neutral`, `.h-dot`, `.h-dot--error`, `.h-dot--success`, `.h-dot--warning`, `.h-icon`, `.h-status`, `.h-status--error`, `.h-status--info`, `.h-status--neutral`, `.h-status--success`, `.h-status--warning`, `.h-verified`, `.h-verified--no`, `.h-verified__b`, `.h-verified__c`, `.h-verified__icon`

- Part: Dot, count, verified
- **Status:** 24px high, radius full, 12 / 16, tokens --color-status-*
- **Dot:** 8px
- **Count:** 20px high
- **Verified:** 16px icon in both states. Verified is filled --blue-600, not verified is a --navy-300 outline

### Tooltip and toast

A tooltip names an icon-only control when someone points at it or reaches it with the keyboard. A toast confirms something that just happened and goes away by itself.

Live example: `design-system.html#feedback`

Classes: `.h-btn`, `.h-btn--secondary`, `.h-iconbtn`, `.h-iconbtn--neutral`, `.h-tip`, `.h-toast`, `.h-toast--error`, `.h-toast--success`, `.h-toasts`, `.h-toasts--static`, `.m-bell`, `.m-bell__body`, `.m-bell__clapper`, `.m-bell__wl`, `.m-bell__wr`, `.m-save`, `.m-save__burst`

- **Tooltip:** --navy-900, white 12 / 16, padding 6 / 10, radius 8, 8px above the control. Appears after 0.3s
- **Toast:** white, radius 16, padding 12 / 16, --shadow-default, 14 / 20, 24px icon circle. Bottom right on desktop, bottom centre on mobile
- **Kinds:** success green, neutral blue, error red
- **Timing:** stays 4 seconds, or until dismissed. Errors stay until dismissed

### Avatar

A person or a clinic, as a photo or as initials when there is no photo.

Live example: `design-system.html#avatar`

Classes: `.h-av`, `.h-av--20`, `.h-av--32`, `.h-av--44`, `.h-av--56`, `.h-av--72`, `.h-av--rounded`

- **Sizes:** 72, 56, 44, 32, 20
- **Shape:** circle for accounts and chat; rounded (radius 16 at 72, 12 at 56) on cards
- **Initials:** --blue-50 fill, --blue-600 text

### Date slot

One day in a booking row. Used in the provider card and the date picker.

Live example: `design-system.html#date-slot`

Classes: `.h-slot`, `.h-slot__date`, `.h-slot__day`

- **Size:** 84 x 44, radius 12, padding 4 / 8
- **Text:** Day 12 / 16 --navy-500, date 14 / 18 --navy-900
- **Hover:** --blue-50 fill, --blue-600 border

### Rating

A score with a star. Outline star at small sizes; filled on a clinic photo and for the stars someone has chosen.

Live example: `design-system.html#rating`

Classes: `.h-meta`, `.h-rating`, `.h-stars`, `.h-stars__burst`, `.h-stars__value`

- **Star:** 12 px, outline, --orange-500
- **Text:** caption 12 / 16
- **Rating input:** 24 px stars. Chosen stars fill one after another, the clicked one bursts

### Pagination dots

Position in a carousel. The current dot is wider.

Live example: `design-system.html#dots`

Classes: `.h-dots`, `.h-dots--inverse`

- **Dot:** 8 × 8px, current 20 × 8px, 12px gap

### Pagination

Moves between pages of results. Click a number or an arrow to try it.

Live example: `design-system.html#pagination`

Classes: `.h-pages`

- **Item:** 40px circle, 14 / 22, 8px gap
- **Current:** --blue-500 fill, white text
- **Hover:** --navy-50 fill
- **Arrows:** disabled on the first and last page

### Checkbox, radio, switch

Checkbox for several choices, radio for one of a set, switch for a setting that applies immediately.

Live example: `design-system.html#selection`

Classes: `.h-check`, `.h-radio`, `.h-seg`, `.h-seg--light`, `.h-seg__pill`, `.m-switch`, `.m-switchrow`

- Part: Segmented control
- **Checkbox, radio:** 20 × 20px, checkbox radius 6
- **Switch:** 36 × 20px, 16px knob. The knob stretches toward where it is going and lands with a small bounce
- **Label:** 14 / 20, 8px gap
- **Track:** 44 high, 4px padding, radius full, --navy-50
- **Option:** 36 high, 14 / 20, 20px side padding; selected sits on a white pill with --shadow-light
- **Disabled option:** --navy-300 text, no hover, cannot be chosen. Used when a provider does not offer video or in-person visits

### Tabs

Switch between views of the same content. Two kinds: the segmented control for two or three short options, and country tabs with a flag on the Global care pages.

Live example: `design-system.html#tabs`

Classes: `.h-ctabs`, `.h-link`, `.h-seg`, `.h-seg__pill`

- **Country tab:** 40px high, radius full, padding 0 / 16, label 14 / 20, flag 20 x 15, 8px gap
- **Selected:** --blue-50 fill, --blue-600 border and text. Hover: darker border
- **Segmented:** see Checkbox, radio, switch

### Text fields

Label above, fully rounded field. Helper or error text sits under the field.

Live example: `design-system.html#fields`

Classes: `.h-field`, `.h-field--error`, `.h-field__hint`, `.h-field__label`, `.h-input`, `.h-input--area`, `.h-otp`, `.m-otp`

- Part: Text area
- **Field:** 40px high, radius full, 16px side padding
- **Label:** 14 / 18, --color-text-heading
- **Border:** --color-border-subtle, focus --color-border-focus
- **Code cell:** 52 × 60px, radius 16
- **Text area:** radius 16, padding 12 / 16, at least 96px high, 14 / 20. Same borders and states as the text field

### Steps

Shows where someone is in a short process, such as verifying a provider profile. Use Back and Next to try it.

Live example: `design-system.html#steps`

Classes: `.h-btn`, `.h-btn--primary`, `.h-btn--secondary`, `.m-steps`, `.m-steps__act`, `.m-steps__bar`, `.m-steps__names`, `.m-steps__track`

- **Step:** 32px circle. Done and current: --blue-600 with white text. To do: white with a --navy-200 border
- **Track:** 4px, --navy-100, filled part --blue-600
- **Finished:** all steps turn green with a tick
- **Labels:** 14 / 20, current --navy-900, others --navy-500

### Search

The main AI search field on the homepage and in the header.

Live example: `design-system.html#search`

Classes: `.h-icon`, `.h-iconbtn`, `.h-iconbtn--neutral`, `.h-iconbtn--primary`, `.h-morph`, `.h-morph__head`, `.h-morph__shaft`, `.h-search`, `.h-search__cancel`, `.h-search__mic`, `.h-search__send`, `.h-search__time`, `.h-search__wave`

- **Height:** 64px
- **Padding:** 8, 24 on the left
- **Text:** 16 / 24
- **Shadow:** --shadow-default

### Dropdown

Filter triggers above search results: specialty, location, insurance.

Live example: `design-system.html#dropdown`

Classes: `.h-dropdown`, `.h-dropdown__trigger`, `.h-filters`, `.h-iconbtn`, `.h-iconbtn--primary`, `.h-menu`, `.h-menu--pop`, `.h-menu__item`, `.h-searchbar`, `.h-searchbar--mobile`, `.h-searchbar__field`, `.m-switch`, `.m-switchrow`

- Part: Search bar, three fields
- Part: Filter bar
- **Trigger:** 36px high, padding 8 / 16, radius full
- **Menu:** 300px wide, padding 8, radius 16
- **Item:** 44px high, padding 12, radius 8, 4px gap between items
- **Bar:** 60px high, radius full, padding 8 / 8 / 8 / 24, 1px --color-border-default, default shadow
- **Fields:** equal width, 16px icon, 16 / 24 text, 1px divider between them
- **Button:** primary icon button, 44px
- **Phones:** only the first field shows; location and insurance move into the Filters sheet
- **When:** shown for "Classic search". "Search with AI" swaps it for the single free-text field with the microphone, and hides the row below
- **Row:** 12px gap, wraps on small screens
- **Reuses:** dropdown, switch

### Date and time picker

A month to pick a day from, then the times for that day. Days with no free time cannot be chosen. Click to try it.

Live example: `design-system.html#datepicker`

Classes: `.h-cal`, `.h-cal__times`, `.h-link`

- **Panel:** 328 wide, padding 16, radius 20, 1px --color-border-subtle
- **Day:** 40px circle, 14 / 20. Today has a --blue-600 ring, the chosen day is filled --blue-600, unavailable days are --navy-300
- **Times:** the time slot from the provider card, three in a row

### Map

The map beside search results and saved lists, and the smaller one on a profile. Click a pin to choose it; the card shows who it is.

Live example: `design-system.html#map`

Classes: `.h-btn`, `.h-btn--primary`, `.h-btn--secondary`, `.h-icon`, `.h-link`, `.h-loc`, `.h-loc__addr`, `.h-loc__list`, `.h-loc__more`, `.h-map`, `.h-map--small`, `.h-map__bg`, `.h-map__expand`, `.h-map__expand--static`, `.h-map__layer`, `.h-map__zoom`, `.h-map__zoom--static`, `.h-mapcard`, `.h-mapcard__actions`, `.h-mapcard__close`, `.h-mapcard__photo`, `.h-mapcard__top`, `.h-meta`, `.h-pin`, `.h-pin--static`, `.h-provider__name`, `.h-rating`, `.h-seg`, `.h-seg--light`, `.h-seg__pill`, `.h-verified`, `.h-verified__b`, `.h-verified__c`, `.h-verified__icon`

- Part: Several locations
- **Map:** radius 20, 1px --color-border-subtle. 584 x 566 beside results
- **Pin:** 28 x 36, --blue-600 with a white dot. Hover: a little larger. Selected: --navy-900, larger, on top of the others
- **Controls:** white, --shadow-default; zoom is one 40px-wide pill, the full-map button a 40px circle. 12px from the edge
- **Map card:** appears for the selected pin, bottom left, 12px from the edges. 320 wide, radius 20, padding 12, 12px gap. Photo 56, radius 12. Close button top right. Reuses verified, rating, secondary and primary buttons
- **Photo crop:** square, taken from the top of the picture so the face is never cut. This is the rule for every provider photo
- **Location row:** radius 12, padding 12 / 16, 1px --color-border-subtle, name 14 / 20, address 12 / 16. Selected: --blue-600 border, --blue-50 fill
- **Default:** the first location. One location: no list, only the address under the map
- **More than three:** the first three show; "Show N more locations" opens the rest in place
- **Get directions:** opens Google Maps for the chosen location in a new tab

### Cards

Cards, from the smallest up to the full provider card. The parts they share, the date slot and the rating, are higher on the page. They are assembled from parts already on this page: tags, links, the verified mark, the save button with its burst, buttons and the rating.

Live example: `design-system.html#cards`

Classes: `.h-acc`, `.h-acc__a`, `.h-acc__item`, `.h-acc__q`, `.h-btn`, `.h-btn--primary`, `.h-btn--secondary`, `.h-btn--sm`, `.h-card`, `.h-clinic`, `.h-clinic__body`, `.h-clinic__media`, `.h-clinic__media--empty`, `.h-clinic__name`, `.h-clinic__rating`, `.h-clinic__save`, `.h-icon`, `.h-iconbtn`, `.h-insurer`, `.h-insurer__link`, `.h-insurer__logo`, `.h-insurer__logo--empty`, `.h-insurer__name`, `.h-insurers`, `.h-link`, `.h-meta`, `.h-pcompact`, `.h-pcompact__avatar`, `.h-pcompact__foot`, `.h-pcompact__id`, `.h-pcompact__place`, `.h-pcompact__save`, `.h-pcompact__top`, `.h-plan`, `.h-plan--popular`, `.h-plan__badge`, `.h-plan__desc`, `.h-plan__mark`, `.h-plan__price`, `.h-provider`, `.h-provider--m`, `.h-provider--t`, `.h-provider__body`, `.h-provider__foot`, `.h-provider__head`, `.h-provider__name`, `.h-provider__photo`, `.h-provider__save`, `.h-provider__sec`, `.h-provider__tags`, `.h-rating`, `.h-review`, `.h-review__arrows`, `.h-review__card`, `.h-review__count`, `.h-review__mark`, `.h-review__nav`, `.h-review__slide`, `.h-seg`, `.h-seg--light`

- Part: Treatment
- Part: Clinic
- Part: Provider, compact
- Part: Provider tile
- Part: Provider card
- Part: Review
- Part: Insurer
- Part: Pricing plan
- Part: Accordion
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
- **Question:** 24 / 32, weight 350, padding 24 above and below, 24px plus icon
- **Answer:** body 16 / 24, --color-text-muted
- **Line:** 1px --navy-100; the open item has a --blue-600 line
- **Open:** the plus turns into a cross and the answer slides open

### Empty state

Shown where a list has nothing in it yet. It says what belongs here and gives one way to start.

Live example: `design-system.html#empty`

Classes: `.h-btn`, `.h-btn--primary`, `.h-btn--secondary`, `.h-empty`

- **Layout:** centred, 16px gap, padding 64 / 40, text up to 440 wide
- **Icon:** shows what is missing (a doctor, a clinic, a search, a chat). 24px in a 64px --blue-50 circle, --blue-600
- **Text:** title H3 24 / 32, body 16 / 24 --color-text-muted
- **Action:** one primary button; a second, secondary one only when there is a real alternative
- **Where:** saved doctors and clinics, search with no results (the map stays), recent chats
- **In Figma:** UI Screens, 07 · Bookmarks: "Saved doctors · empty" and "Saved clinics · empty"

### My appointments

The patient's own page for visits, outside the AI chat. It opens from the calendar icon in the account controls and from "My appointments" in the mobile menu. The header is left out here; see Header. Built only from parts above. Switch the tabs to see each list.

Live example: `design-system.html#appointments`

Classes: `.h-appt`, `.h-appt__actions`, `.h-appt__date`, `.h-appt__dot`, `.h-appt__main`, `.h-appt__more`, `.h-appt__note`, `.h-appt__photo`, `.h-appt__side`, `.h-apptlist`, `.h-apptmore`, `.h-apptmore__menu`, `.h-apptpage`, `.h-apptpage__head`, `.h-apptpage__title`, `.h-btn`, `.h-btn--danger`, `.h-btn--primary`, `.h-btn--secondary`, `.h-btn--sm`, `.h-icon`, `.h-link`, `.h-meta`, `.h-provider__name`, `.h-seg`, `.h-seg__pill`, `.h-status`, `.h-status--error`, `.h-status--info`, `.h-status--neutral`, `.h-status--success`, `.h-status--warning`, `.h-verified`, `.h-verified__b`, `.h-verified__c`, `.h-verified__icon`

- Part: My appointments
- **Tabs:** Upcoming, Requests, Past, each with a count. Segmented control
- **Row:** card with padding 12, radius 20: date block, 56px photo, name, specialty, time and place, status, actions
- **Statuses:** Confirmed, Requested, New time, Completed, Cancelled
- **Actions:** Confirmed: directions or join video, reschedule, cancel. New time: accept, choose another, decline. Requested: cancel request. Past: book again, leave a review
- **Empty:** the empty state with "Find a doctor"
- **Mobile:** the row stacks: date and status on top, actions full width below

### Dialog and file upload

A dialog sits over the page for one focused task. This one changes the profile photo and holds the upload area.

Live example: `design-system.html#dialog`

Classes: `.h-btn`, `.h-btn--primary`, `.h-btn--secondary`, `.h-dialog`, `.h-dialog__actions`, `.h-dialog__close`, `.h-dialog__head`, `.h-dialog__text`, `.h-drop`, `.h-file`, `.h-file--done`, `.h-file--error`, `.h-file__bar`, `.h-scrim`

- Part: Change profile photo
- **Dialog:** 560 wide (960 for settings), radius 24, padding 32, 24px gap, title 24 / 24 weight 500, 32px close button
- **Behind it:** the page is dimmed
- **Upload area:** radius 16, padding 40, --blue-50 fill, --navy-100 border; --blue-600 dashed border while a file is over it
- **File row:** 320 wide, radius 12, padding 12, 32px icon circle, name 14 / 20, detail 12 / 16, 4px progress bar
- **Close:** the cross, Cancel, the Esc key, or a click outside

### AI chat

The parts of a conversation with the assistant: the two message types and the field for asking.

Live example: `design-system.html#chat`

Classes: `.h-chat`, `.h-composer`, `.h-composer__btn`, `.h-composer__btn--send`, `.h-msg`, `.h-msg--you`, `.h-msg__from`

- **Your message:** --blue-50 bubble, radius 16, padding 16, sender 14 / 20 --blue-600, text 16 / 24
- **Assistant:** no bubble, same text styles
- **Field:** 56px high, radius full, padding 12, 32px buttons. Send is disabled until there is text

### Floating assistant button

Optional. A small round button in the bottom right corner that reopens the AI assistant after its panel has been hidden. It can be left out of the first release.

Live example: `design-system.html#fab`

Classes: `.h-count`, `.h-count--alert`, `.h-fab`, `.h-icon`

- **Button:** 40px circle, --blue-600, white 16px icon, --shadow-default
- **Place:** fixed, 24px from the right and bottom edges, above page content
- **Hover:** darker fill, grows slightly

### Motion

How things move across the product. The rules are here; the list of places and the exact values are folded away below.

Live example: `design-system.html#motion`

Classes: `.h-btn`, `.h-btn--secondary`, `.h-link`

- Part: Rules
- Part: Where it is used
- Part: Spring values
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

Live example: `design-system.html#skeleton`

Classes: `.h-card`, `.h-clinic`, `.h-clinic__body`, `.h-provider`, `.h-provider__body`, `.h-provider__head`, `.h-provider__sec`, `.h-skel`, `.h-slots`, `.h-tile`, `.h-tile__id`

- **Fill:** --navy-100 with a lighter band that moves left to right, 1.4s. With reduced motion it stays still
- **Shape:** same size and radius as the part it stands for
- **Use:** search results, saved lists, profile sections. Not for buttons the user is waiting on; those use the button loading state

## Open items

- Insurance logos. Which insurance companies to show, and permission to use their logos. The logos in the design are examples.
- Reviews. Real provider reviews for the For providers page. The current ones are placeholders.
- FAQ. We draft the answers, the client corrects and approves them.
- Homepage search. Does the hero field open the AI chat, and what exactly does "Search with AI" in the header do?
- Sign-in methods. Which ways to sign in, register and reset a password are supported. Decides the "Try another method" link.
- Unclaimed profiles. Who receives a "Request appointment" sent to a profile nobody has claimed. It also conflicts with the pricing page, where the request form is a paid feature.
- Provider portal. Scope of the claim flow and the provider workspace.
- My appointments. Confirm the entry in the header island, next to notifications.
- Social links. The Facebook, YouTube, Instagram and TikTok addresses for the footer. The icons are in place; the links still have to be added.
- Footer links in Figma. The site footer now has Insurance plans and Blog. Update the Figma footer (desktop, tablet, mobile) to match.
- Components in Figma. Move everything from the design system page into clean Figma components, including the parts that exist only on the site so far, and replace the third-party leftovers and duplicates.
- Specialty icons. The full named set.
- States. Disabled states, card states and the interactive states audit promised to the developers.
- "See phone number". A shorter label where it does not fit.
- Login. The third slide.
- Photos. Licensed photos inside the existing illustrations.
- Status and badgesStatus names. The profile, appointment and billing labels are our wording from the provider portal draft. The final list of states and their names depends on the product decisions that are still open.
- Tooltip and toastNew. Neither is in Figma yet. Both are my proposal from our colours and radii.
- TabsDifferent from Figma. The Figma country tab is 56px high with a 16px medium label and a blue line below. Here it follows our tags and dropdowns: smaller text, pill shape, no line. The Figma component should be updated to match once you approve this.
- Text fieldsNew. The text area is not in Figma yet.
- Date and time pickerNew. Figma has no calendar; the "Any day" filter and "More" on the provider card need one. This is my proposal, built from the date slot colours.
- CardsSample content. The first review is the one on the Figma screen; the other two are placeholders until the client sends real reviews. The fade between reviews is my proposal.
- CardsInsurer logos. These logos are examples. The final list and permission to use each logo come from the client.
- My appointmentsNew page. Modelled on how Zocdoc shows appointments, with our two flows (request and booked slot). Not in the approved Figma screens yet; the Figma draft sits inside the chat layout. Open points: whether Requests is its own tab or mixed into Upcoming, and whether cancelling needs a reason.
- Dialog and file uploadStates not drawn in Figma yet. The dimmed background, the dragged-over state, upload progress, an uploaded file and an upload error are not on the approved screens. All of them here are my proposal.
- AI chatDifferences from Figma. The Figma field has a third button on the left with a gradient outline; I left it out because its purpose is not labelled. The disabled send state and the focus border are my proposal. The chat sidebar and its list items are in Figma and are not added here yet.
- Floating assistant buttonOptional part. In Figma it appears on one screen only (the homepage with the assistant hidden). The hover and the new-reply count are my proposal.
- SkeletonNew section. Skeletons are not in the Figma file yet. These follow the card sizes above; say if you want a different look before they go to Figma.

## Files

- `assets/tokens.css`: all tokens as CSS custom properties
- `assets/components.css`: component styles
- Icons: Lucide, 1.5px stroke; pack in `assets/hospital-icons.zip`
- Logos: `assets/hospital-logos.zip`
- Fonts: `assets/hospital-fonts.zip` (Aspekta 250, 350, 400, 500; Space Mono 400)
