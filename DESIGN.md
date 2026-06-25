# Design System: jrsh — Tuition Management Platform
**Project ID:** projects/4157315209877145175
**Source screen analyzed:** "jrsh Landing Page" (projects/4157315209877145175/screens/169e22d978d34c2a9cba3ed185384066)
**Linked Stitch design system asset:** assets/16067020388580574782 ("jrsh Brand")

## 1. Visual Theme & Atmosphere

Warm, airy, and credible — the kind of confidence a parent needs before handing a stranger access to their child's education, without tipping into corporate coldness. The page breathes: generous `py-24` rhythm between sections, a `max-w-7xl` content column that never crowds the edges, and soft organic blob shapes drifting behind hero and CTA imagery that keep the seriousness of "tuition management" from feeling sterile. Long-throw, color-tinted shadows (`shadow-primary/20`, `shadow-gold/20`, `shadow-forest/20`) replace flat gray drop-shadows everywhere a brand-colored button appears, giving every CTA a soft halo rather than a hard edge. The overall density is restrained: one idea per section, one clear visual anchor (a photo, a card grid, a CTA) per scroll.

## 2. Color Palette & Roles

| Descriptive Name | Hex | Tailwind token | Functional Role |
|---|---|---|---|
| Deep Forest Green | `#173a2c` | `forest` | Headings, dark section backgrounds (For Parents, footer), the "All" filter chip, the dark CTA button reserved for the tutor-facing audience |
| Bright Emerald Green | `#1e7a5a` | `primary` | Primary buttons/links/active states; the brand's default interactive color; tinted shadows (`shadow-primary/20`); icon-chip accents |
| Warm Marigold Gold | `#eab04c` | `gold` | The "New" badge dot, star ratings, the parent-facing CTA button, check-icons in the benefits list — gold consistently marks *trust signals and delight*, never structural UI |
| Muted Sky Blue | `#3f86b5` | `sky` | Used exclusively for "Online" — the tag on tutor photos, the "Online" filter chip, and the matching icon-chip for the "Track progress" step. Never used decoratively, exactly as specified |
| Warm Cream | `#fbf7ef` | `cream` | Page background; input field fill; neutral filter-chip background |
| Pure White | `#ffffff` | (literal `white`) | Card surfaces (tutor cards, step cards, floating mini-cards, search panel) |
| Soft Warm Border | `#ece4d4` | `warm-border` | 1px hairline borders on every white card and input, and the divider rule in the hero stat row |
| White-on-Primary | `#ffffff` | `on-primary` | Text/icon color sitting on top of `primary`-colored surfaces |

**Opacity-tinted ink, not gray:** secondary/tertiary text is never a separate gray — it's the section's own ink color at reduced opacity: `text-forest/70` (body copy), `text-forest/60` (card meta/captions), `text-forest/40` (small-caps eyebrow labels), and the inverse `text-white/60` / `text-white/40` on dark (forest) sections. This keeps every section monochromatic-plus-accent rather than introducing a fourth neutral gray.

## 3. Typography Rules

- **Headline font:** Bricolage Grotesque, loaded at weight 800 and pushed to `font-black` in markup — extra-bold, tight (`tracking-tight`), used for every `h1`/`h2`/`h3`, the big stat numbers (2,000+, 30+, 4.9★), and the step-card numerals (01/02/03).
- **Body font:** Plus Jakarta Sans (weights 400/500/600) — the default body face for paragraphs, nav links, and button labels.
- **Configured but unused on this screen:** the Tailwind config also defines `display` and `label` font roles pointed at Public Sans (weights 700/800/900), available for future screens that need a typographic voice distinct from both the headline and body faces (e.g. dense data tables or dashboard labels) — don't invent a third face without checking whether Public Sans already covers the need.
- **Scale:** Hero headline runs `text-5xl` → `text-7xl` at the `lg` breakpoint; section headings are `text-4xl`/`text-5xl`; card titles `text-xl`/`text-2xl`; body copy `text-lg`/`text-xl` for lead paragraphs, default size for card descriptions, `text-sm`/`text-xs` for meta and eyebrow labels.

## 4. Component Stylings

* **Buttons:** Always pill-shaped (`rounded-full`), always `font-bold`, generous horizontal padding (`px-8` to `px-12`). Six variants in active use, chosen by *which audience or surface* the button sits on, not by importance alone:
  - **Primary (green fill):** `bg-primary text-white`, tinted shadow `shadow-primary/20–30` — the default action everywhere.
  - **Primary outline:** `border-2 border-primary text-primary`, fills `bg-primary/5` on hover — the secondary action paired with a primary button.
  - **Gold fill:** `bg-gold text-forest` — reserved for the parent-facing CTA ("Start your journey"), reinforcing gold-as-trust-signal.
  - **Forest fill:** `bg-forest text-white` — reserved for the tutor-facing CTA ("Apply to tutor") and the active state of toggles/chips.
  - **White-on-color:** `bg-white text-primary` — used only inside a bright-green (`bg-primary`) panel, e.g. the Final CTA band.
  - **Ghost outline on dark:** `border-2 border-white/40 text-white`, `hover:bg-white/10` — the secondary CTA on dark or saturated backgrounds.
  - All buttons share `hover:scale-105 active:scale-95 transition-all` for a consistent soft "press" micro-interaction.

* **Cards/Containers:** Three roundness tiers depending on the card's weight in the hierarchy, all on a `bg-white` surface with a `border-warm-border` hairline:
  - **Standard cards** (tutor result cards): `rounded-2xl` (28px), `shadow-sm` at rest, `hover:shadow-lg`.
  - **Feature cards** (step/how-it-works cards): `rounded-[2rem]` (32px), `shadow-sm` at rest, `hover:shadow-xl` *and* `hover:-translate-y-2` — these lift, not just brighten, on hover.
  - **Hero-adjacent mega-containers** (search panel, the tutor-CTA photo frame, the Final CTA band): an even larger custom radius — `rounded-[2.5rem]` (40px) to `rounded-[3rem]` (48px) — reserved for the one or two largest containers per page so they read as "stage" elements rather than ordinary cards.
  - **Floating mini-cards** (hero tutor-profile and progress callouts): smaller `rounded-xl` (16px), `shadow-xl`, absolutely positioned and overlapping the hero photo, each with a slow ambient animation (`animate-bounce`/`animate-pulse` on multi-second durations) so they feel alive without being distracting.
  - **Icon chips:** a recurring sub-component — `w-16 h-16 rounded-2xl bg-{color}/10` with the same color icon centered inside; the fill color rotates (primary → gold → sky) across a row of steps to differentiate items while keeping the same shape.

* **Inputs/Forms:** `bg-cream` fill (no visible border in resting state — `border-transparent`), `rounded-2xl`, left-padded (`pl-12`) to make room for a leading icon, `focus:ring-primary focus:border-primary` for a clear single-color focus state. Inputs always sit inside a white "mega-container" card rather than directly on the page background.

* **Decorative shapes:** A custom `.organic-blob` utility (`border-radius: 60% 40% 30% 70% / 60% 30% 70% 40%`) renders true asymmetric blobs (not just rounded rectangles), used as low-opacity (`/5`–`/20`) fills behind hero imagery and inside the bright-green Final CTA band — the one place geometry is allowed to be irregular.

## 5. Layout Principles

- **Container:** every section wraps content in `max-w-7xl mx-auto px-8` — full-bleed only for the section background color, never for content.
- **Vertical rhythm:** sections use `py-16` to `py-24`; this is consistent enough that swapping section order wouldn't break the page's pacing.
- **Section background alternation:** cream (default) → translucent white (How It Works) → cream (Find a Tutor) → **forest dark** (For Parents) → cream (For Tutors) → white (Curriculums) → **bright primary green** (Final CTA) → **forest dark** (Footer). Dark/saturated sections are used sparingly and always to mark a shift in audience or intent (parents vs. tutors, final conversion push), not decoratively.
- **Image/text split sections** use `grid lg:grid-cols-2 gap-16 items-center`, with `order-1`/`order-2` flipped between the Parents and Tutors sections so the two mirrored sections don't feel like a copy-pasted template.
- **Image treatment:** real (non-stock-feeling) photography at `rounded-2xl`–`rounded-[2rem]`, `shadow-xl`/`shadow-2xl`, often with an organic blob bleeding out from behind one corner. Each `<img>` carries a detailed `data-alt` prompt describing exactly the lighting/mood/subject wanted — when generating new screens, write image descriptions with this same level of specificity (lighting, age/role of subject, emotional tone, brand-palette callback) rather than a generic placeholder.

---
💡 This file is the source of truth for future Stitch prompts on this project — reference it (or the underlying asset `assets/16067020388580574782`) instead of restating raw hex/font values each time.
