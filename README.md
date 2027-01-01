# Color Combo Skill

An AI design skill that turns a brief into a color palette for an interface, poster, slide, or campaign.

Color Combo selects from [28 curated palettes](references/palettes.md) or builds a custom palette around your brand colors. It assigns each color a role, checks contrast between adjacent colors, and can apply the result to your existing CSS tokens.

## Compatibility

Color Combo uses the [Agent Skills](https://agentskills.io/home) format and works with these coding assistants.

<div align="center">

![Codex](https://img.shields.io/badge/Codex-17695E?style=flat)
![Claude Code](https://img.shields.io/badge/Claude%20Code-A34729?style=flat)
![Cursor](https://img.shields.io/badge/Cursor-252525?style=flat)
![Antigravity](https://img.shields.io/badge/Antigravity-2856B6?style=flat)
![GitHub Copilot](https://img.shields.io/badge/GitHub%20Copilot-24292F?style=flat)
![Kiro](https://img.shields.io/badge/Kiro-6939A8?style=flat)
![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-4056BC?style=flat)
![Windsurf](https://img.shields.io/badge/Windsurf-006859?style=flat)

</div>

## Installation

1. Install interactively (choose your target agent & scope):
```Bash
npx skills add saksham-joshi/Color-Combo-Skill
```

2. Install globally (available across all projects):

```Bash
npx skills add saksham-joshi/Color-Combo-Skill -g
```
3. Verify it installed:

```Bash
npx skills list

# Or globally: 

npx skills ls -g
```
---

## Installation for Claude Code (Native Plugin)
Inside an active Claude Code terminal session, run:

```sh
/plugin install saksham-joshi/Color-Combo-Skill
```

Verify: Run `/skills` inside Claude Code to confirm it appears as active.

---

## Try it

> Use $color-combo-skill to make my booking page feel calmer while keeping the Reserve button easy to find.

**P24 · Sand and deep teal** gives the page a warm background and makes the primary action stand out by reversing the text and background colors.

| Color | Page | Reserve button |
| --- | --- | --- |
| Sand `#F0EDE4` | Background | Label |
| Deep teal `#004741` | Text | Fill |

The pair measures **9.071:1** in either direction, passing the contrast target for normal text. To check another pair, replace the hex values below.

```sh
python scripts/contrast.py 004741 F0EDE4
```

Run the command without arguments to check the full catalog.

## Color combinations

<details>
<summary><strong>22 pairs</strong></summary>

| ID | Combination | Hex codes |
| --- | --- | --- |
| P01 | Copper and cocoa | `#C87740` `#2E1F26` |
| P02 | Latte and mint | `#E4DDD3` `#00A19B` |
| P03 | Cream and berry | `#F2EFE7` `#8B004A` |
| P04 | Citron and pine | `#CCDA47` `#0A3625` |
| P05 | Apricot and teal | `#F2B759` `#0A4A3C` |
| P17 | Mint and charcoal | `#21F1A8` `#171717` |
| P18 | Peach and burgundy | `#FFC6A8` `#741A2F` |
| P19 | Lava and midnight | `#FF4103` `#001621` |
| P20 | Black and neon green | `#141414` `#2BEE34` |
| P21 | Turmeric and malt | `#FFBE0B` `#2A2312` |
| P22 | Milk and grass | `#FFFDF1` `#59C749` |
| P23 | Sprout and canopy | `#E4FD97` `#2D3E2C` |
| P24 | Deep teal and sand | `#004741` `#F0EDE4` |
| P25 | Violet and acid lime | `#3C1A47` `#B6FF00` |
| P26 | Hot pink and porcelain | `#FD1843` `#FFF9FA` |
| P27 | Wine and parchment | `#7F011F` `#F5EBD0` |
| P28 | Orange and milk | `#EC5E27` `#FDFDF1` |
| P29 | Plum and milk | `#381932` `#FFF3E6` |
| P30 | Indigo and vanilla | `#282B4A` `#EEEBDA` |
| P31 | Cherry and alabaster | `#890149` `#F3F3E7` |
| P32 | Forest and leaf | `#064734` `#E0FFC2` |
| P33 | Royal blue and cream | `#014BAA` `#F8F3F0` |

</details>

<details>
<summary><strong>6 trios</strong></summary>

Use the colors in order as dominant (60%), secondary (30%), and accent (10%) to start.

| ID | Combination | Hex codes |
| --- | --- | --- |
| T01 | Lilac, tangerine, plum | `#B08AC4` `#F0642A` `#4A1A5C` |
| T02 | Raspberry, lime, petal | `#C23F66` `#DDEB84` `#F9C6D2` |
| T03 | Cobalt, olive, ice | `#1A2AB5` `#8C8B2E` `#DCE4F7` |
| T04 | Forest, mint, butter | `#0C4B34` `#CFE4D6` `#F3E29A` |
| T05 | Burnt orange, aubergine, brass | `#C4500F` `#3D1030` `#D9A441` |
| T06 | Oxblood, blush, poppy | `#6B0F18` `#E9BDB4` `#D82817` |

</details>

---

## 👨‍💻 Developer

<div align="center">

<table>
<tr>
<td align="center">

<img src="https://raw.githubusercontent.com/saksham-joshi/saksham-joshi/main/assets/self/SakshamJoshi-bw-rounded-corner.png" width="100" style="border-radius: 50%;" alt="Saksham Joshi">

### Saksham Joshi

[![GitHub](https://img.shields.io/badge/GitHub-saksham--joshi-7d278e?style=for-the-badge&logo=github)](https://github.com/saksham-joshi)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/sakshamjoshi27)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-24aedd?style=for-the-badge&logo=About.me)](https://sakshamjoshi.com)
[![Email](https://img.shields.io/badge/Email-Contact-D14836?style=for-the-badge&logo=gmail)](mailto:social.sakshamjoshi@gmail.com)

</td>
</tr>
</table>

</div>
