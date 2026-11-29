# Colormaps

Jedi Knight and Mysteries of the Sith do not store a texture as a full-colour picture. Most materials (`.mat` files) are a grid of palette indexes: each pixel is a number from 0 to 255. A **colormap** (`.cmp`) is the 256-colour palette a level uses to turn those numbers into actual colours, plus lighting tables the engine uses as the scene gets darker.

The same texture can look completely different under two colormaps. A leftover sky that is a coherent pink-violet under one palette can turn orange or a flat magenta under another. When this catalogue shows a render or a contact-sheet cell, the caption says which colormap was used, and whether that match is confirmed or a best guess.

## Confirmed versus best guess

A match is **confirmed** when a shipped level (including MotS in-engine cutscene levels and the hidden S6L1 level) actually loads the texture, and the first world colormap of that level is used to draw it. If several levels load it, the catalogue uses the colormap most of them share.

A match is a **best guess** when no level in either game loads the texture. The contact sheet marks those guesses in red with a question mark.

## Why older images looked purple {#why-older-images-looked-purple}

Older images of these textures were drawn with `dflt.cmp`, a placeholder palette rather than a real level look. Under it, many materials collapse to a harsh magenta (the level-specific slots 192–254 in that palette) instead of their intended colours. The images in this catalogue now use each texture's real level colormap, or a best guess where no level loads it.

!!! tip "Get the tool"
    The Python script used to make these images is free to use: [`mat_png_export.py` on GitHub](https://github.com/Drumsin/jk-mots-unused-content/blob/main/tools/mat_png_export.py) ([how to run it](https://github.com/Drumsin/jk-mots-unused-content/blob/main/tools/README-mat_png_export.md)).

!!! tip "Still purple with the right palette?"
    It's worth checking what a texture is for before "fixing" it. Multiplayer team-colour skins such as `kyt4bodf` are purple on purpose.

<figure class="finding-figure" markdown="1">
![The leftover 13sky set and the level-12 skies under three colormaps. Top row, the placeholder dflt.cmp: many cells collapse to flat magenta, which is why older images looked purple. Middle row, 12escape.cmp: a coherent pink-violet cloud family. 12sky3 is the real ceiling sky of 12escape.jkl; 12sky is a MotS-only texture in the same family. Bottom row, m4escape.cmp: purple-orange, patchy on 13sky04 and 13sky07.](assets/colormaps/13sky-compare.webp)
<figcaption>The leftover 13sky set and the level-12 skies under three colormaps. Top: the placeholder <code>dflt.cmp</code>, which is why older images looked purple — many of these skies collapse to flat magenta. Middle: Jedi Knight <code>12escape.cmp</code>, the best fit, a coherent pink-violet family. <code>12sky3</code> is the real ceiling sky of <code>12escape.jkl</code>; <code>12sky</code> is a MotS-only texture in the same family. Bottom: MotS <code>m4escape.cmp</code>, the runner-up, purple-orange and patchy on <code>13sky04</code> and <code>13sky07</code>.</figcaption>
</figure>

The bright orchid flecks on `12sky3`, `12sky` and, more heavily, `13sky04` are painted into those textures using the shared purple slots 185–187, which every stock palette keeps, so they look the same in-game and are not a palette mistake.

<figure class="finding-figure" markdown="1">
![Palette strips comparing dflt.cmp, 12escape.cmp and 01narsh.cmp, with a mark at slot 192 where the level-specific colours begin.](assets/colormaps/palette-dflt-compare.webp)
<figcaption>The placeholder <code>dflt.cmp</code> next to two real level palettes. A mark at slot 192 shows where the level-specific colours begin: a long run of bright magenta in <code>dflt.cmp</code> is why unmatched textures used to come out purple. Jedi Knight and Mysteries of the Sith share the same 256 colours in <code>dflt.cmp</code> and in <code>01narsh.cmp</code>, so only one of each is shown.</figcaption>
</figure>

## The 13sky textures {#the-13sky-textures}

MotS ships six unused sky materials — `13sky`, `13sky02`, `13sky04`, `13sky05`, `13sky06` and `13sky07` — in `Resource\JKMRES.GOO`. No shipped level in either game loads them. The `13` prefix is the cut Jedi Knight level 13 (the Moldy Crow / Ruusan chapter; see [Finding 6](b-other-cut-levels.md#finding-6)).

They were compared under every stock colormap. The best fit is Jedi Knight's `12escape.cmp`, the colormap of the preceding level 12 (Escape the Cargo Ship). Under it, all six read as one pink-violet cloud family, and they match `12sky3`, the real ceiling sky of `12escape.jkl`, and `12sky`, a MotS-only texture in the same family. The runner-up is MotS `m4escape.cmp`, which gives a purple-orange look and goes patchy on `13sky04` and `13sky05` (and, in the figure above, `13sky07`). The comparison is in the figure in [Why older images looked purple](#why-older-images-looked-purple).

That pick is still a **best guess**: no level file names these materials. It is a strong guess, because the six textures only hang together as one sky under the level-12 palette, and they likely belonged to the cut level-13 sky.

<a id="s6l1-and-m4escape"></a>The hidden MotS level `S6L1.jkl` sits loose inside `Resource\VIDEO\UNSUPPORTED.ZIP`, not in the episode. Its world colormap list is `M4escape.cmp` first, then `01narsh.cmp`, and it lists the sky material `m4sky4.mat`. Dark Kyle in that level is [Finding 19](d-unused-scripts.md#finding-19). `m4escape.cmp` is a real shipped colormap (it is also in Jedi Knight). It is a reasonable runner-up for the leftover 13sky set, but it is not the pick that makes those six textures match the level-12 skies.

## Reserved palette slots

Every stock Jedi Knight and Mysteries of the Sith colormap uses the same 256-slot layout. The chart below shows stock `dflt.cmp`, which is identical in both games. Indices 0–191 and 255 are shared by every stock level colormap; slots 192–254 change from level to level, with a few exceptions noted on the chart itself.

<figure class="finding-figure" markdown="1">
![Jedi Knight and Mysteries of the Sith stock colormap palette layout. A numbered 16-by-16 grid of dflt.cmp colours, with labels for each reserved range, yellow outlines on the fullbright slots, cyan outlines on indices 0 and 255, and the level-specific slots 192–254 shown as one magenta block with the slot numbers kept, plus notes on what uses those slots and which stock files are exceptions.](assets/colormaps/reserved-slots.webp)
<figcaption>Stock colormap palette layout, drawn from <code>dflt.cmp</code>. Yellow outlines mark fullbright slots (1–31 and 63), which stay the same colour at all 64 light levels in every stock colormap. Cyan outlines mark the two fixed specials: index 0 (black, used for transparent texels) and index 255 (white). The magenta block covers the 63 level-specific slots, 192–254, which <code>dflt.cmp</code> fills with magenta.</figcaption>
</figure>

## Stock palettes

Each strip below is one colormap's 256 colours, left to right from index 0 to 255. These are the main world colormaps shipped in JK `Res2.gob` and MotS `JKMRES.GOO`. Palettes that both games share have the same 256 colours, so each of those is shown once. Short lighting variants such as `01redmap.cmp` and `16red.cmp` are omitted here. `dflt.cmp` is shown in the comparison figure above, not as a level palette. MotS `01narsh2.cmp` and `41escort.cmp` are unused by any regular level; see [Finding 27](f-headers-dates.md#finding-27).

<figure class="finding-figure" markdown="1">
![Palette strips for the main Jedi Knight and Mysteries of the Sith level colormaps, grouped into palettes both games share, Jedi Knight only, and Mysteries of the Sith only, with a mark at slot 192. 01narsh2 and 41escort are marked unused.](assets/colormaps/palette-stock-levels.webp)
<figcaption>Main world colormaps from JK <code>Resource\Res2.gob\misc\cmp</code> and MotS <code>Resource\JKMRES.GOO\misc\cmp</code> — palette index 0 is on the left, 255 on the right, with a mark at slot 192 where the level-specific colours begin. Shared palettes have the same 256 colours in both games. MotS-only <code>01narsh2.cmp</code> and <code>41escort.cmp</code> are unused.</figcaption>
</figure>

## Related findings

- [Finding 3](a-barons-hed.md#finding-3) — a palette for the leftover 05 (Baron's Hed) sky textures
- [Finding 6](b-other-cut-levels.md#finding-6) — unused level 13 textures, including 13sky
- [Finding 7](b-other-cut-levels.md#finding-7) — 16world, whose first published render used a guessed MotS colormap and looked snowy
- [Finding 19](d-unused-scripts.md#finding-19) — Dark Kyle in S6L1
- [Finding 27](f-headers-dates.md#finding-27) — colormaps no regular level loads
- [Finding 43](textures.md#finding-43) — unused Katarn farm and house textures
- [Unused texture contact sheet](appendix-b-texture-sheet.md)
