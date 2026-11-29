# Appendix G. Change log

## v1.0

First published version (57 pages): findings A-G, the cross-game check (Appendix F) and the comment pass.

## v2.0: Rev after community modder KnightCop feedback

Community modder KnightCop reviewed the first published version and wrote that some models and textures looked like ones used in multiplayer maps, that a sound looked like one JK uses, and that the little tractor model and the many unused Morgan Katarn home textures were missing. Thank you, KnightCop. Every point was checked again against both games, including every multiplayer, CTF and Kill-the-Fool map.

### What changed

| Asset | Ships in | Evidence | Change |
|---|---|---|---|
| 03trcr.3do (tractor) + 5 textures | MotS JKMRES | Identified from community modder KnightCop's screenshot. Shipped only in MotS, used by neither game. | Added (section H) |
| 03wswt1a-d, 03went, 03went1, 03went2, 03wstr1a, 03wstr1c, 03pict1d | MotS JKMRES | Matched pixel for pixel to community modder KnightCop's screenshots. MotS-only, used by neither game, including multiplayer. | Added (section H) |
| 03wstr1b.mat | JK Res2 | The plain wood grain in the same screenshot. Used by JK level 3 (03katarn). | Noted as used |
| 129 MotS-only 03/04 textures | MotS JKMRES | Sweep of all 272 level 3/4 textures in both games. | Added with a contact sheet ([katarn_home_mats.csv](https://github.com/Drumsin/jk-mots-unused-content/blob/main/references/katarn_home_mats.csv) ([download](https://github.com/Drumsin/jk-mots-unused-content/raw/main/references/katarn_home_mats.csv))) |
| 179 .ai0/.ai2 files (114 JK, 65 MotS) | JK Res2, MotS JKMRES | The engine loads name.ai0 on Easy and name.ai2 on Hard (OpenJKDF2 sithAIClass_LoadEntry). Variants of used .ai files are used. | Moved to used; lists and counts updated ([kc_feedback_ai_difficulty_files.csv](https://github.com/Drumsin/jk-mots-unused-content/blob/main/references/kc_feedback_ai_difficulty_files.csv) ([download](https://github.com/Drumsin/jk-mots-unused-content/raw/main/references/kc_feedback_ai_difficulty_files.csv))) |
| i00ky71z.wav | JK Res1hi | Commented-out drowning grunt; the drowning slot plays i00ky71t.wav, a different recording that is heard in the game. | Clarified in section C |
| 00techamb05.wav, 16metalcreak01.wav | JK Res1hi | JK never plays them; MotS levels and multiplayer maps refer to them by name. | Caveat reworded |

### What was checked and did not change

- Models and textures in multiplayer maps: every asset named in this document, every entry on the contact sheet and every row of both unreferenced lists (1,990 names) was searched again by full name, by name without the extension and by substring in every level of both games, every multiplayer, CTF and Kill-the-Fool map, the cutscene levels, S6L1, static.jkl, models.dat, sabers.dat, items.dat, and every template, cog, puppet, sound set, particle, sprite and AI file. Comments were left out, and any hit in a file that is itself loaded was looked at by hand. Apart from the AI difficulty files, nothing turned out to be loaded. The other hits were name collisions, for example "sphere" inside sphere.par, "sign" as a cog surface name, or "tree" in the map title "Tree Canopy".
- Sounds: each JK sound called unused was compared by name, with siblings (such as the "t" and "z" takes of a line), and by waveform against all 690 sounds in both games. None is a copy of a sound the games play. The bike sounds bikeacl1/biketrn1 (used in JK level 4) and the bartender line i00mn19z (used by 01_bartender.cog in level 1) were already marked as used. If the sound community modder KnightCop meant is not one of these, the file name would settle it.
- Cut weapons: the community restoration of the Tusken prod and the early Repeater gun (community modders Shimstock and KnightCop) matches the leftovers already described in section E (the prdv, prgv, prdp and prdg prod models and repv/repp). The only other trace in the data is the menu strings "Repeater" and "Repeater Gun" in jkstrings.uni, and those name the final weapon 6, which is in the game.

## v2.1: community theories from community modder Shimstock (s5 E-Web gunner, ligt prod projectile)

Community modder Shimstock's notes were added to finding 34 (s5.3do) and to the ligt.3do part of the "Internal project name and personal folders" finding, both labelled Community theory (Shimstock) and Speculative, with the file evidence for and against. Also added: the s5.3do source path (MotS JkMiss folder) and an eweb.3do render. Thank you, Shimstock.

The wording for community theories that are not yet confirmed by a file is "Community theory (Name) — Speculative, not yet linked by any file" (or "Speculative" where a shorter label is used).

## v2.2: unused voices, an unfinished saber throw, Warning Sense, and other leftovers

Thank you to community modder Shimstock for a set of notes that led to most of the additions and corrections below, and to Cogking, a developer on the original game who helped create the COG scripting language, for confirming that the Jedi Knight developers were experimenting with a saber throw.

What changed:

- Finding 2: the leftover level-05 Crow and TIE bomber animations are a paired sky dogfight; the transport animation is a path through the level. The written frame rates do not match, so the files as shipped would not finish together. Credited to community modder Shimstock.
- Finding 5/6 reworded to rely only on game-file evidence.
- Finding 7: dropped "snowy" as a fact about 16world. The pale colors came from a guessed MotS colormap; a complete JK colormap shows a dark valley and a tower, not snow. The colors are uncertain.
- Finding 12: the voiceuu folder has 46 files, not 26. That includes 28 civilian, rebel and announcement clips (previously counted as 26), 15 Ka'Pa the Hutt lines in Huttese, and 3 Abron Mar lines from leftover in-engine cutscenes that the shipped episode never plays. Credited to community modder Shimstock for the folder. Ka'Pa's lines were identified while re-checking this document.
- Finding 20: added rep0.3do, the repeater's earlier unused projectile. Credited to community modder Shimstock.
- Finding 23: added community modder Shimstock's speculative notes on kystab (possibly the Tusken prod melee) and kyrepel0 (a dropped radial push; Boc uses +force_repel with his own animation). Corrected the earlier claim that sab0.3do is used in both games. Short notes on unused +force_lightning2/3/4 templates and leftover MotS +force_repel templates.
- Finding 24: no evidence for a Kaerobani boss fight. His unused body (kb.3do) stands. The leftover S4L1 opening-cutscene script plays kb74107–kb74109, but those files do not ship in JKMRES, voiceuu or JKMsndLO.goo, so the lines were likely cut from the finished video (not yet compared line by line). Credited to community modder Shimstock for raising the lines.
- Finding 44 (new): an unfinished JK saber throw (sab0.3do with a solid green blade, sab0.key, and an un-fired +force_saber template). MotS later shipped a working version. Credited to Cogking, a developer on the original game who helped create the COG scripting language, for confirming the saber-throw experiments. The model itself turned up while re-checking this document's asset lists. Appendix F's earlier "used in both games" row for sab0.3do is superseded by this correction.
- Finding 45 (new): MotS force_warning.cog, an unused "Warning Sense" Force power written for bin 38, which shipped as Force Push. An in-game test in the original executable confirmed the flags are set, with no visible effect. No other cog reads those flags.
- Finding 45: added community modder DarkahnKiralv's independent check of the MotS executable, which also found no warning effect tied to the flags.
- Intro: a short paragraph on how MotS cutscenes were filmed in the game engine and recorded to .san videos, and that CUTSCENES.ZIP holds earlier JKL setups. Credited to community modder Shimstock.
- Housekeeping: the flagged-comment count is 6,688 (the previous text said 6,680). The tractor render uses colormap 20val.cmp, a best guess, instead of the darker 03house.cmp used in the v2.1 PDF.

## Site navigation (preview, not a numbered findings release)

The web catalogue's sidebar is now organised by topic rather than by the version that added a finding. "H. Added after community feedback" and "I. Added in v2.2" are no longer section titles. The findings themselves are unchanged:

- Finding 42 (the Katarn farm tractor) moved to [Weapons, items and models](e-weapons-animations-models.md#finding-42).
- Finding 43 (unused farm and house textures) moved to [Unused textures](textures.md#finding-43).
- Finding 44 (the unfinished JK saber throw) moved to [Weapons, items and models](e-weapons-animations-models.md#finding-44).
- Finding 45 (Warning Sense) moved to [Unused and orphaned scripts](d-unused-scripts.md#finding-45).

Old addresses such as `h-community-feedback/` and `i-added-in-v22/` still resolve, with the original `#finding-…` anchors, and point at the new pages. Version history stays here. A new [Colormaps](colormaps.md) page records how the texture images in this catalogue were coloured.

## Site cleanup: drop repeated findings and figures that do not teach (preview, not a numbered findings release)

A pass through the catalogue for repeated information and figures that showed the same thing twice, the same concern as the kyt4bodf row on the Colormaps page. What changed:

- Finding 42 (the Katarn farm tractor) now appears only on [Weapons, items and models](e-weapons-animations-models.md#finding-42). The [Unused textures](textures.md#finding-42) page keeps the old anchor and points there.
- Finding 44 (the unfinished saber throw) now appears only on [Weapons, items and models](e-weapons-animations-models.md#finding-44). The [Scripts](d-unused-scripts.md#finding-44) page keeps the old anchor and points there.
- The Colormaps before/after and the 13sky family grid are now one figure: a `dflt.cmp` row was added to the grid, and the separate before/after was dropped. The [Why older images looked purple](colormaps.md#why-older-images-looked-purple) heading still lands on that figure. The "Still purple with the right palette?" tip is unchanged.
- Finding 7's swatch and the unused-texture contact sheet now show `16world.mat` with `04farm.cmp`, the same palette as the corrected render, instead of the snowy `10cargo.cmp` guess.
- The placeholder-palette strips now show one `dflt.cmp` and two real palettes, not a second identical `dflt` or `01narsh` strip. The stock-palette sheets were merged into one figure that marks the shared palettes once and flags unused MotS `01narsh2.cmp` and `41escort.cmp`.
- Finding 3's sky comparison dropped the `10cargo.cmp` panel, which looked like the `04farm.cmp` result, and keeps the contrasting `01narsh.cmp` panel. Finding 5's swatch now shows only `13wcanw2`, the leftover wall that was not already visible on the models above it.
- The short "S6L1 and M4escape" section was folded into the 13sky section; the old `#s6l1-and-m4escape` address still works. Prose that only restated the reserved-slots chart was cut.
- [Appendix A](appendix-a-unreferenced-lists.md) now keeps its counts and points at [Data Files](data-files.md) instead of listing the same tables again. The home-page intro and "About this document" were merged. Finding 23 now points at Finding 44 instead of the old "section I" page. [Appendix F](appendix-f-cross-game-check.md) footnotes the old sab0 "used in both games" row. [Appendix E](appendix-e-credits.md) points at this change log instead of the Appendix G stub.

## Site header, subpage banners, and tables of contents (preview, not a numbered findings release)

- The header now uses the hooded-statue pixel logo, with matching tab and home-screen icons.
- Subpages show a shorter strip of the unused-content banner; the home page keeps the taller banner.
- Pointer stubs that only send readers to a finding's real page (for example Scripts `#finding-44`) are no longer headings, so they do not appear in the table of contents. Finding numbers are unchanged. Old anchors still work.

## Colormaps: 12sky3 flecks and the 12sky line (preview, not a numbered findings release)

- The 13sky-grid caption now calls only `12sky3` a real sky of `12escape.jkl`; `12sky` is MotS-only. A short note under the figure explains that the bright orchid flecks on `12sky3`, `12sky` and `13sky04` are painted into those textures, not a palette mistake.

## Colormaps: tighter sky grid and retuned palette figures (preview, not a numbered findings release)

- The 13sky grid no longer includes the `10cargo.cmp` row, which repeated the wrong-palette lesson already taught by `dflt.cmp`. The remaining rows are the placeholder, the best fit and the runner-up. The other palette figures were retuned so labels use the site type, a mark at slot 192 shows where level-specific colours begin, and the reserved-slots chart shows the actual magenta of those slots.

## v2.3: site-themed PDF, redundancy cleanup and colormap fixes

29 November 2026

- A print-ready PDF in the site's rust-and-gold look, with the same cover, colours and layout as the web catalogue.
- Figures keep their original white backgrounds and plain labels, so they stay readable if the site theme changes.
- The reserved-slots colormap chart is the original version.
- This release also includes the earlier site cleanup and colormap corrections already described above.

## Site navigation: lettered chapters restored (preview, not a numbered findings release)

The sidebar is back to the earlier convention: a flat, lettered list of findings (A–I) and appendices (A–G), with no topic groups or landing pages. [H. Unused textures](textures.md) and [I. Colormaps](colormaps.md) keep their current homes and finding numbers. The short Enemies and characters link list is gone; those findings stay in the chapters where they are written.
