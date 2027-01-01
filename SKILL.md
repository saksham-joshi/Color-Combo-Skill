---
name: color-combo-skill
description: Choose, check, and apply color combinations for frontend UI and visual design using 28 curated palettes. Use when users ask for matching colors, brand accents, themes, CSS color tokens, dark mode, or contrast fixes, or indirectly ask to make a page feel warmer, give a dashboard clearer hierarchy, make a CTA stand out, or unify clashing colors in a poster, slide, or campaign. Also use when a new design leaves the color direction open. Skip unrelated layout and functionality changes.
---

# Color Combo

Choose one defensible palette and map it to the actual design. Give alternatives only when requested or when a constraint forces a tradeoff.

## Inputs

Identify the medium and the most important content or action. Read available screenshots, tokens, brand rules and copy for audience, mood, mode, fixed colors and imagery. Infer missing details from context and state material assumptions. Ask only if the answer would change the choice and cannot be inferred.

## Process

1. **Set priorities.** Preserve fixed colors and existing semantic roles. Translate mood into visible decisions such as warm surfaces, restrained saturation or a single vivid focal point. For a repair, isolate the conflicting roles first.
2. **Compare candidates.** Read [the palette index](references/palettes.md). Shortlist two combinations that fit the brief. Compare them against adjacent imagery, text density, focal contrast and brand constraints. Prefer the one needing fewer changes to meet those needs. Treat industry cues as suggestions. If neither fits, build around the supplied colors and mark the result custom.
3. **Assign roles.** For UI, map canvas, surface, text, action and on-action to existing tokens. Add secondary text, borders, focus, hover and status colors where used. Reuse colors and invert a strong pair for buttons. Test each theme separately. For graphics, assign field, headline, detail and accent. Start trios at the printed 60/30/10 proportions by area and adjust for photography and legibility.
4. **Verify adjacent colors.** From this skill folder run `python scripts/contrast.py` for the catalog or `python scripts/contrast.py 004741 F0EDE4` for specific opaque sRGB colors. An equivalent calculator works too. Target 4.5:1 for normal text, 3:1 for large text (24 CSS px or 18.67 px bold) and 3:1 for meaningful UI boundaries and graphics against adjacent colors. Compare before rounding. Check the weakest background under text on photos or gradients, including composited opacity. Reassign failing colors, add a solid backing or derive a shade if allowed. Retest.
5. **Deliver in context.** For implementation requests, apply the mapping in the project's existing format and inspect rendered states when possible. For advice, use the format below. Honor any requested output format, including code only.

## Recommendation format

Use these four lines per direction. Repeat role and check entries as needed.

    Choice - [ID or custom] | [specific reason tied to the brief]
    Roles - [role] #RRGGBB ([source, supplied, added or derived])
    Checks - [foreground] on [background] [ratio]:1 [result or limitation]
    Use - [placement, area or state guidance]

### Examples

Input - Make the booking page calmer. Keep the reserve button easy to find.

    Choice - P24 | Warm sand softens the page while deep teal anchors the booking action.
    Roles - canvas and button label #F0EDE4 (source), text and button fill #004741 (source)
    Checks - teal on sand and reverse 9.071:1 pass for normal text
    Use - Reserve the solid teal block for Reserve. Underline secondary links.

Input - Give a garden club poster a dark background and one bright highlight.

    Choice - T04 | Butter picks out the date against a forest field.
    Roles - field #0C4B34 (source), copy #CFE4D6 (source), date #F3E29A (source)
    Checks - mint on forest 7.589:1 and butter on forest 7.799:1 pass for normal text
    Use - Set both directly on forest. Butter on mint measures only 1.028:1.

## Limits and final checks

- Never invent source values, measured ratios or test results. Keep source hex codes intact in the index. Identify every adjustment. If the index is missing, disclose that and use supplied or custom colors.
- If locked colors fail, report the affected pairing and suggest a permitted placement. If measurement or preview is unavailable, mark that check unverified. A pair check alone cannot establish full accessibility or print fidelity.
- Confirm the focal element stands out at delivery size, all used states remain readable and meaning survives without hue alone. Use labels, shapes or underlines. Check that delivered tokens and reported colors agree.
