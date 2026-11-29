# Colormaps

Jedi Knight and Mysteries of the Sith do not store a texture as a full-colour picture. Most materials (`.mat` files) are a grid of palette indexes: each pixel is a number from 0 to 255. A **colormap** (`.cmp`) is the 256-colour palette a level uses to turn those numbers into actual colours, plus lighting tables the engine uses as the scene gets darker.

The same texture can look completely different under two colormaps. A leftover sky that is a coherent pink-violet under one palette can turn orange, pale blue, or a flat magenta under another. When this catalogue shows a render or a contact-sheet cell, the caption says which colormap was used, and whether that match is confirmed or a best guess.

## Confirmed versus best guess

A match is **confirmed** when a shipped level (including MotS in-engine cutscene levels and the hidden S6L1 level) actually loads the texture, and the first world colormap of that level is used to draw it. If several levels load it, the export uses the colormap most of them share.

A match is a **best guess** when no level in either game loads the texture. The contact sheet marks those guesses in red with a question mark. Guesses in this catalogue were made in two steps: an automatic pick (the stock colormap that showed the fewest magenta pixels, or the colormap of a close name sibling), and then, for leftovers that still looked wrong, a by-eye check against every stock colormap.

## How the images were re-exported

An earlier export used `dflt.cmp` as a fallback whenever a texture had no level to follow. `dflt.cmp` is a placeholder palette, not a real level look. Under it, many materials collapse to a harsh magenta, which is index 1 in that palette rather than the intended colour.

In November 2026 the materials were re-exported with a small tool, now in this repository as `tools/mat_png_export.py`, that walks each game's levels and follows every material, 3DO, sprite, particle and cog those levels name — including `static.jkl`, multiplayer item files, the MotS cutscene levels in `Resource\VIDEO\CUTSCENES.ZIP`, and hidden S6L1 in `Resource\VIDEO\UNSUPPORTED.ZIP`. It never falls back to `dflt.cmp`.

Working notes from that re-export recorded that the number of badly magenta images dropped from 384 to 38 once textures were matched to a real level colormap. About 440 unused or still-unmatched textures were then rechecked under every stock colormap and picked by eye. About 240 MotS textures remain best guesses because they look nearly identical under every colormap, so the eye cannot honestly prefer one. Those three counts were not independently re-tallied for this page from the original `dflt.cmp` export.

The leftover magenta after the rematch is not always a mistake. Kyle's multiplayer team-colour skins such as `kyt4` are meant to be purple.

<figure class="finding-figure" markdown="1">
![Left: 13sky, 13sky04 and kyt4bodf exported with the placeholder dflt.cmp, which turns the skies into flat magenta. Right: the same files after rematching. The skies show real cloud detail (this earlier pass used 01narsh.cmp; the later by-eye pick for 13sky is 12escape.cmp, below). kyt4bodf stays purple, because that is the intended multiplayer team colour.](assets/colormaps/purple-fix-before-after.webp)
<figcaption>Left: 13sky, 13sky04 and kyt4bodf exported with the placeholder <code>dflt.cmp</code>, which turns the skies into flat magenta. Right: the same files after rematching. The skies show real cloud detail (this earlier pass used <code>01narsh.cmp</code>; the later by-eye pick for 13sky is <code>12escape.cmp</code>, below). <code>kyt4bodf</code> stays purple, because that is the intended multiplayer team colour.</figcaption>
</figure>

<figure class="finding-figure" markdown="1">
![Palette strips comparing JK dflt.cmp, JK 12escape.cmp, JK 01narsh.cmp, MotS dflt.cmp and MotS 01narsh.cmp.](assets/colormaps/palette-dflt-compare.webp)
<figcaption>The placeholder <code>dflt.cmp</code> palettes next to real level palettes. A long run of bright magenta in <code>dflt.cmp</code> is why unmatched textures used to come out purple.</figcaption>
</figure>

## The 13sky textures {#the-13sky-textures}

MotS ships six unused sky materials — `13sky`, `13sky02`, `13sky04`, `13sky05`, `13sky06` and `13sky07` — in `Resource\JKMRES.GOO`. No shipped level in either game loads them. The `13` prefix is the cut Jedi Knight level 13 (the Moldy Crow / Ruusan chapter; see [Finding 6](b-other-cut-levels.md#finding-6)).

They were compared under every stock colormap. The best fit is Jedi Knight's `12escape.cmp`, the colormap of the preceding level 12 (Escape the Cargo Ship). Under it, all six read as one pink-violet cloud family, and they match `12sky` and `12sky3`, the real skies of `12escape.jkl`. The runner-up is MotS `m4escape.cmp`, which gives a purple-orange look and goes patchy on `13sky04` and `13sky05` (and, in the sheet below, `13sky07`). Other palettes, such as `10cargo.cmp`, punch holes in the clouds.

That pick is still a **best guess**: no level file names these materials. It is a strong guess, because the six textures only hang together as one sky under the level-12 palette, and they likely belonged to the cut level-13 sky.

<figure class="finding-figure" markdown="1">
![A grid of 13sky and 12sky textures under three colormaps. Top row, 12escape.cmp: a coherent pink-violet cloud family, with 12sky and 12sky3 matching the leftover 13sky set. Middle row, m4escape.cmp: purple-orange, patchy on 13sky04 and 13sky07. Bottom row, 10cargo.cmp: pale blue with magenta holes in several 13sky cells.](assets/colormaps/13sky-compare.webp)
<figcaption>13sky and the real level-12 skies under three colormaps. Top: <code>12escape.cmp</code>, the best fit — a coherent pink-violet family that matches <code>12sky</code> / <code>12sky3</code>. Middle: MotS <code>m4escape.cmp</code>, the runner-up, purple-orange and patchy on <code>13sky04</code> and <code>13sky07</code>. Bottom: <code>10cargo.cmp</code>, which is the wrong sky entirely.</figcaption>
</figure>

## S6L1 and M4escape {#s6l1-and-m4escape}

The hidden MotS level `S6L1.jkl` sits loose inside `Resource\VIDEO\UNSUPPORTED.ZIP`, not in the episode. Its world colormap list is `M4escape.cmp` first, then `01narsh.cmp`. The level also lists the sky material `m4sky4.mat`. Dark Kyle in that level is [Finding 19](d-unused-scripts.md#finding-19).

`m4escape.cmp` is a real shipped colormap (it is also in Jedi Knight). It is a reasonable runner-up for the leftover 13sky set, but it is not the pick that makes those six textures match the level-12 skies.

## Reserved palette slots

Every stock Jedi Knight and Mysteries of the Sith colormap uses the same 256-slot layout. The chart below shows stock `dflt.cmp`, which is identical in both games. Indices 0–191 and 255 are shared by every stock level colormap; slots 192–254 change from level to level, with a few exceptions noted on the chart itself.

<figure class="finding-figure" markdown="1">
![Jedi Knight and Mysteries of the Sith stock colormap palette layout. A numbered 16-by-16 grid of dflt.cmp colours, with labels for each reserved range, a box around the level-specific slots 192–254, and notes on what uses those slots and which stock files are exceptions.](assets/colormaps/reserved-slots.webp)
<figcaption>Stock colormap palette layout, drawn from <code>dflt.cmp</code>. Yellow outlines mark fullbright slots (1–31 and 63), which the chart measures as the same colour at all 64 light levels in every stock colormap. Cyan outlines mark the two fixed specials: index 0 (black, used for transparent texels) and index 255 (white). The white box covers the 63 level-specific slots, 192–254, which <code>dflt.cmp</code> fills with magenta.</figcaption>
</figure>

The left side is the 256 colours in index order, 16 to a row. The right-hand labels name the colour families in each shared block: fullbright greens, reds and yellow-browns in 1–15; fullbright light blues, oranges and a blue in 16–31; grey ramps in 32–63 (with 63 a black that is never shaded); blue-grey ramps in 64–95; then peach, yellow-to-dark-red, lime, rust, reds, blues, copper, tan, greens and purples up through 191.

The chart also records index histograms from about 3,600 stock Jedi Knight and MotS 3DO material cells. Fullbright slots 1–31 show up heavily on saber blades, Force-effect materials, computer screens, signs, lamps and jetpack exhaust. Kyle, MotS Mara and stormtrooper materials use none of the 192+ slots, so they look right in any level. Jedi Knight Mara materials, and some level-only creatures and props, do use those slots and need their own level colormap — the classic “pink” problem when those materials are drawn with `dflt.cmp`.

A short list of exceptions found in the stock files is on the chart, including MotS `54sith.cmp` nudging a few shared slots, Jedi Knight tint maps treating index 0 differently, and Jedi Knight `04farm.cmp` making index 255 magenta instead of white. The layout comes from a byte-by-byte compare of 32 stock colormaps (21 Jedi Knight, including `uicolormap` and the tint maps, and 11 MotS). The colour-family names are descriptive, read from the RGB values. The chart notes that light tables apply to software rendering; hardware or 3D mode may not make fullbright colours glow.

## Stock palettes

Each strip below is one colormap's 256 colours, left to right from index 0 to 255. These are the main world colormaps shipped in JK `Res2.gob` and MotS `JKMRES.GOO`. Short lighting variants such as `01redmap.cmp` and `16red.cmp` are omitted here. `dflt.cmp` is shown in the comparison figure above, not as a level palette.

<figure class="finding-figure" markdown="1">
![Palette strips for the main Jedi Knight level colormaps: 01narsh, 03house, 04farm, 06baron, 09fuel, 10cargo, 11pic, 12escape, 15maw, 16fall, 17sarris, 19descent, 20val and m4escape.](assets/colormaps/palette-jk-levels.webp)
<figcaption>Main Jedi Knight level colormaps from <code>Resource\Res2.gob\misc\cmp</code> — palette index 0 is on the left, 255 on the right.</figcaption>
</figure>

<figure class="finding-figure" markdown="1">
![Palette strips for the main Mysteries of the Sith level colormaps: 01narsh, 01narsh2, 03house, 06baron, 09fuel, 10cargo, 41escort, 54sith and m4escape.](assets/colormaps/palette-mots-levels.webp)
<figcaption>Main Mysteries of the Sith level colormaps from <code>Resource\JKMRES.GOO\misc\cmp</code>.</figcaption>
</figure>

## Related findings

- [Finding 3](a-barons-hed.md#finding-3) — a palette for the leftover 05 (Baron's Hed) sky textures
- [Finding 6](b-other-cut-levels.md#finding-6) — unused level 13 textures, including 13sky
- [Finding 7](b-other-cut-levels.md#finding-7) — 16world, whose first published render used a guessed MotS colormap and looked snowy
- [Finding 19](d-unused-scripts.md#finding-19) — Dark Kyle in S6L1
- [Finding 27](f-headers-dates.md#finding-27) — colormaps no regular level loads
- [Finding 43](textures.md#finding-43) — unused Katarn farm and house textures
- [Unused texture contact sheet](appendix-b-texture-sheet.md)
