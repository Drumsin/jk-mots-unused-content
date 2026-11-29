# D. Unused and orphaned scripts

<div class="finding-head" markdown="block">
<span class="game-icons" aria-label="Mysteries of the Sith"><span class="game-icon game-icon--mots" title="Mysteries of the Sith">MotS</span></span>
## 13. Kaerobani base: Mara quip triggers and other unused cogs {#finding-13}
</div>

<p class="finding-rating">
<span class="finding-rating__label">Rating:</span>
<span class="rating-pill rating-pill--new"><svg class="rating-pill__icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 1 9 9l-8 3 8 3 3 8 3-8 8-3-8-3z"/></svg>Likely new</span>
</p>

| Game | Archive | Internal path / files |
|---|---|---|
| MotS | Episode\JKM.GOO | cog\s4l3_bad_feeling.cog, s4l3_didn't_i_just.cog, s4l3_get_a_ship.cog, s4l3_this_is_easy.cog, s4l3_how_to_pull.cog, s4l3_cant_believe.cog, s4l3_looks_like_trouble.cog, s4l3_better_way.cog (31 s4l3 cogs in total) |

31 cogs named for the Kaerobani base level are never loaded by it. Eight are trigger cogs for Mara one-liners; they print subtitle string IDs 10043, 10000 and 43003 (the strings themselves live in the MotS voice/string archive). Others cover safety tunnels, crate storage, the palace exit and a ship generator.

**Evidence**

```
# s4l3_badfeeling.cog
#
# Mara says a smart-ass line about lazy pirates.
#
# [RD]
```

**Sources**

- No earlier source found.

<div class="finding-head" markdown="block">
<span class="game-icons" aria-label="Mysteries of the Sith"><span class="game-icon game-icon--mots" title="Mysteries of the Sith">MotS</span></span>
## 14. s2l1_murder.cog and other Nar Shaddaa scenes {#finding-14}
</div>

<p class="finding-rating">
<span class="finding-rating__label">Rating:</span>
<span class="rating-pill rating-pill--new"><svg class="rating-pill__icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 1 9 9l-8 3 8 3 3 8 3-8 8-3-8-3z"/></svg>Likely new</span>
</p>

| Game | Archive | Internal path / files |
|---|---|---|
| MotS | Episode\JKM.GOO | cog\s2l1_murder.cog, cog\s2l1_nicereeyee.cog, cog\s2l2_ballet.cog |

s2l1_murder.cog is an unused scripted scene: ReeYee threatens and shoots a Rodian (sound variables are commented "greedo freaking out" and "oh no! tragedy has struck!"). s2l1_nicereeyee.cog is a related pedestrian-attack trigger. s2l2_ballet.cog sets up three AI "dancers" on a patrol route.

**Evidence**

```
# S2L1_murder.cog
#
# Greedo shot and killed in his home by gangster!
#
# [TT]
```

**Sources**

- No earlier source found.

<div class="finding-head" markdown="block">
<span class="game-icons" aria-label="Jedi Knight"><span class="game-icon game-icon--jk" title="Jedi Knight">JK</span></span>
## 15. Rahn on the escape ship, and a missing 17_rahnlines.cog {#finding-15}
</div>

<p class="finding-rating">
<span class="finding-rating__label">Rating:</span>
<span class="rating-pill rating-pill--new"><svg class="rating-pill__icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 1 9 9l-8 3 8 3 3 8 3-8 8-3-8-3z"/></svg>Likely new</span>
</p>

| Game | Archive | Internal path / files |
|---|---|---|
| JK | Episode\JK1.GOB | cog\16a_rahn.cog |
| JK | Resource\Res2.gob | cog\darkjedi_sariss.cog |

16a_rahn.cog would play a Rahn line on a timer at the start of level 16, with "different files for light side and dark side"; it is unused. darkjedi_sariss.cog waits for a message from 17_rahnlines.cog, which does not ship; only 17a_rahnlines.cog exists.

**Evidence**

```
16a_rahn.cog:        # 16a_Rahn's line  /  # Plays Rahn's voice after timer at startup.
darkjedi_sariss.cog: // Receives message from 17_rahnlines.cog once game starts
```

**Sources**

- No earlier source found.

<div class="finding-head" markdown="block">
<span class="game-icons" aria-label="Jedi Knight"><span class="game-icon game-icon--jk" title="Jedi Knight">JK</span></span>
## 16. An early COG syntax {#finding-16}
</div>

<p class="finding-rating">
<span class="finding-rating__label">Rating:</span>
<span class="rating-pill rating-pill--new"><svg class="rating-pill__icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 1 9 9l-8 3 8 3 3 8 3-8 8-3-8-3z"/></svg>Likely new (observation)</span>
</p>

| Game | Archive | Internal path / files |
|---|---|---|
| JK | Episode\JK1.GOB | cog\vectortest.cog, wallceltest.cog, slidetest.cog, redlight.cog, simple_door.cog, togldoor.cog, rotate_plat.cog |
| JK | Resource\Res2.gob | cog\door_switch.cog, gen_move.cog |

These test and utility cogs declare symbols on numbered lines (`0: surface slideSurf 0`) and use `desc=`, unlike the shipped format. This looks like a pre-release COG syntax that survived in test scripts.

**Evidence**

```
vectortest.cog:
0:    surface        slideSurf    0
0:    flex        speed           0.1
0:    vector        vec        0
0:    int        animId        0    local
```

**Sources**

- No earlier source found.

<div class="finding-head" markdown="block">
<span class="game-icons" aria-label="Jedi Knight"><span class="game-icon game-icon--jk" title="Jedi Knight">JK</span></span>
## 17. bddefault.ai: a "Baby Drugon" {#finding-17}
</div>

<p class="finding-rating">
<span class="finding-rating__label">Rating:</span>
<span class="rating-pill rating-pill--new"><svg class="rating-pill__icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 1 9 9l-8 3 8 3 3 8 3-8 8-3-8-3z"/></svg>Likely new</span>
</p>

| Game | Archive | Internal path / files |
|---|---|---|
| JK | Resource\Res2.gob | misc\ai\bddefault.ai |

An AI file for a baby drugon. No model or template uses it; the shipped drugon uses dudefault.ai.

**Evidence**

```
# BDDEFAULT.AI
#
# Baby Drugon AI
# All difficulty levels
#
# [CR]
```

**Sources**

- No earlier source found.

<div class="finding-head" markdown="block">
<span class="game-icons" aria-label="Jedi Knight and Mysteries of the Sith"><span class="game-icon game-icon--jk" title="Jedi Knight">JK</span> <span class="game-icon game-icon--mots" title="Mysteries of the Sith">MotS</span></span>
## 18. Files that shipped scripts and models point to, but that do not exist {#finding-18}
</div>

<p class="finding-rating">
<span class="finding-rating__label">Rating:</span>
<span class="rating-pill rating-pill--new"><svg class="rating-pill__icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 1 9 9l-8 3 8 3 3 8 3-8 8-3-8-3z"/></svg>Likely new / Partly known</span>
</p>

| Game | Archive | Internal path / files |
|---|---|---|
| MotS | Resource\VIDEO\UNSUPPORTED.ZIP | S6L1 .jkl -> S6L1_lighttube2.cog (missing) |
| MotS | Resource\VIDEO\CUTSCENES.ZIP | cutscenes.goo episode.jk -> s5l2_ocs.jkl, finale.jkl (missing) |
| JK | Resource\Res2.gob | xtank*b.3do -> xtank2.mat; r2x1.3do -> railclr.mat; repv.3do -> ft-*.mat; shard0.3do -> 00_glass.mat |

Dangling references show what was renamed or dropped late. The hidden S6L1 level loads S6L1_lighttube2.cog, which is not in UNSUPPORTED.ZIP. The cutscene episode lists s5l2_ocs.jkl and finale.jkl, but the archive holds s5_ocs and s5_finale instead. MotS items.dat names item_supershields.cog and icwrenc*.bm. xtank2.mat and railclr.mat exist in neither game.

Checked across both games: JK's shard0.3do (used) asks for 00_glass.mat, which JK does not ship but MotS ships and uses. The repv.3do hand textures (ft-*) are likewise missing from JK but present, unused, in MotS.

The complete list is in [missing_references.csv](https://github.com/Drumsin/jk-mots-unused-content/blob/main/references/missing_references.csv) ([download](https://github.com/Drumsin/jk-mots-unused-content/raw/main/references/missing_references.csv)).

**Evidence**

```
S6L1.jkl:  49:    S6L1_lighttube2.cog
S6L1.jkl:  7:    S6L1_lighttube2.cog    0 -1 activate01.wav
```

**Sources**

- No earlier source found for most entries.

<div class="finding-head" markdown="block">
<span class="game-icons" aria-label="Mysteries of the Sith"><span class="game-icon game-icon--mots" title="Mysteries of the Sith">MotS</span></span>
## 19. Dark Kyle in S6L1 {#finding-19}
</div>

<p class="finding-rating">
<span class="finding-rating__label">Rating:</span>
<span class="rating-pill rating-pill--partly"><svg class="rating-pill__icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 2A10 10 0 0 0 2 12a10 10 0 0 0 10 10 10 10 0 0 0 10-10A10 10 0 0 0 12 2m0 2a8 8 0 0 1 8 8 8 8 0 0 1-8 8z"/></svg>Partly known</span>
</p>

| Game | Archive | Internal path / files |
|---|---|---|
| MotS | Resource\VIDEO\UNSUPPORTED.ZIP | S6L1 .jkl (template darkkyle, kk.3do) |
| MotS | Resource\JKMRES.GOO | cog\61darkjedi_kyle.cog, 3do\kk.3do |

S6L1 defines a darkkyle template (kk.3do, 20,000 health) and JKMRES ships 61darkjedi_kyle.cog ("Mission's Dark Kyle" [YB]). The level never loads that cog; it only loads 61darkjedi_mara.cog. How Dark Kyle is driven in the level was not verified.

**Evidence**

```
61darkjedi_kyle.cog: # DARKJEDI_KYLE.COG
```

**Sources**

- A Steam community guide says Dark Kyle appears in the garbage room of S6L1. S6L1 itself sits loose in Resource\VIDEO\UNSUPPORTED.ZIP. Its first world colormap is `M4escape.cmp`, and the level lists the sky texture `m4sky4.mat` — see the [Colormaps](colormaps.md#s6l1-and-m4escape) page.

<figure class="finding-figure" markdown="1">
![kk.3do (Dark Kyle)](renders/kk.png)
<figcaption>kk.3do (Dark Kyle)</figcaption>
</figure>

<div class="finding-head" markdown="block">
<span class="game-icons" aria-label="Jedi Knight"><span class="game-icon game-icon--jk" title="Jedi Knight">JK</span></span>
## 44. An unfinished saber throw in Jedi Knight {#finding-44}
</div>

<p class="finding-rating">
<span class="finding-rating__label">Rating:</span>
<span class="rating-pill rating-pill--partly"><svg class="rating-pill__icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 2A10 10 0 0 0 2 12a10 10 0 0 0 10 10 10 10 0 0 0 10-10A10 10 0 0 0 12 2m0 2a8 8 0 0 1 8 8 8 8 0 0 1-8 8z"/></svg>Partly known</span>
</p>

<p class="finding-added">Added in v2.2.</p>

| Game | Archive | Internal path / files |
|---|---|---|
| JK | Resource\Res2.gob | 3do\sab0.3do, 3do\mat\sabvbld.mat, 3do\key\sab0.key |
| JK | Episode\JK1.GOB (and most other JK levels) | template +force_saber (model3d=sab0.3do); no cog fires it |

`sab0.3do` is a lightsaber with a solid bright-green blade. The blade mesh uses `SABVBLD.MAT`, whose pixels are all palette index 1: pure green (0, 255, 0) in every JK colormap. Ordinary sabers in JK have no blade model, because the game draws the blade in the engine. A matching spin animation, `sab0.key` (8 frames at 15 fps, from the same Sab0 project), is referenced by no puppet, cog or level.

Almost every JK level still lists a `+force_saber` template that uses this model, but no JK cog ever calls `FireProjectile` or `CreateThing` on it, and JK has no saber-throw inventory power. Mysteries of the Sith later shipped a working saber throw (`force_saberthrow.cog`, with later models such as `sab0gree`). The green-shaft model was the experimental JK version of that idea.

This was easy to miss, and an earlier version of this document wrongly removed `sab0.3do` from the unused list because every JK level names it (see Finding 23 and Appendix F). Being listed in a level template is not the same as being fired. Cogking, a developer on the original game who helped create the COG scripting language, confirmed that the developers were experimenting with a saber throw; the green-shaft model turned up while re-checking this document's asset lists.

**Evidence**

```
sab0.3do: saber model with a solid blade mesh; material SABVBLD.MAT is 8-bit, all pixels palette index 1 (pure green in every JK colormap)
sab0.key: 8 frames, 15 fps, from the same Sab0.prj; unreferenced
+force_saber appears in almost every JK JKL; no JK cog fires it; JK items.dat has no f_saberthrow
MotS ships force_saberthrow.cog and later saber-throw models (sab0gree and related)
```

**Sources**

- Cogking, a developer on the original game who helped create the COG scripting language, confirmed that the developers were experimenting with a saber throw.
- The green-shaft model (sab0.3do in Res2.gob) turned up while re-checking this document's asset lists.

<figure class="finding-figure" markdown="1">
![sab0.3do, the unused JK saber-throw model with its solid green blade (colormap JK 01narsh)](renders/sab0.png)
<figcaption>sab0.3do, the unused JK saber-throw model with its solid green blade (colormap JK 01narsh)</figcaption>
</figure>

<figure class="finding-figure" markdown="1">
![sab0.3do with sab0.key: the unused throw spin (all eight frames overlaid, then each frame in order)](renders/sab0_spin.png)
<figcaption>sab0.3do with sab0.key: the unused throw spin (all eight frames overlaid, then each frame in order)</figcaption>
</figure>

<figure class="finding-figure" markdown="1">
![sabg.3do, a normal JK in-hand saber grip with no blade mesh (the game draws the blade in the engine)](renders/sabg.png)
<figcaption>sabg.3do, a normal JK in-hand saber grip with no blade mesh (the game draws the blade in the engine)</figcaption>
</figure>

<figure class="finding-figure" markdown="1">
![MotS sab0gree.3do, the later shipped saber-throw model, for comparison](renders/sab0gree.png)
<figcaption>MotS sab0gree.3do, the later shipped saber-throw model, for comparison</figcaption>
</figure>

<div class="finding-head" markdown="block">
<span class="game-icons" aria-label="Mysteries of the Sith"><span class="game-icon game-icon--mots" title="Mysteries of the Sith">MotS</span></span>
## 45. Warning Sense: an unused MotS Force power that never got an effect {#finding-45}
</div>

<p class="finding-rating">
<span class="finding-rating__label">Rating:</span>
<span class="rating-pill rating-pill--new"><svg class="rating-pill__icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 1 9 9l-8 3 8 3 3 8 3-8 8-3-8-3z"/></svg>Likely new</span>
</p>

| Game | Archive | Internal path / files |
|---|---|---|
| MotS | Resource\JKMRES.GOO | cog\force_warning.cog |

MotS still contains an unused Force-power script, `force_warning.cog`, titled "Warning Sense" and written for inventory bin 38. On activate it plays the standard Force-cast animation and sets player flags that the script itself comments as `JK_TF_WARNINGON` (0x400), `WARNINGLOW` (0x800) and `WARNINGHIGH` (0x1000). Rank 1 sets 0x400, rank 2 sets 0xC00, rank 3 sets 0x1400 and rank 4 sets 0x1C00. Shutting the power off clears 0x1C00. No other cog in JK or MotS sets or reads those bits: every other `jkGetFlags` check in the scripts looks only at 0x20, the Persuasion flag.

This is not an old name for a power that shipped. MotS still has a separate script for each shipped Force power. Force Push, which occupies bin 38 in the shipped `items.dat` (`f_push`, `cog=force_push.cog`), is a targeted shove cloned from Force Pull. Force Seeing, Far Sight, Persuasion and the rest are also still present as their own scripts and use different flags or effects. Nothing in `items.dat`, any level, or any other cog points at `force_warning.cog`, so the game never loads it. The script itself looks unfinished: it lists a mana cost of 5 but never spends mana, and it never starts the timer or pulse that would turn the flags off.

A temporary test in the original Mysteries of the Sith executable, hooking this script to the Force Push inventory slot, confirmed that the engine accepts and reports the flags (0x400, 0xC00, 0x1400 and 0x1C00). There was no visible change to the screen, the HUD, the Force meter or the automap; enemies still attacked, and fall damage was still taken. The flags are set, but the effect they were meant to switch on was never implemented.

Separately, community modder DarkahnKiralv reached the same conclusion from a disassembly of the original Windows MotS executable. He followed the three individual flag bits (0x400, 0x800 and 0x1000; the rank values 0xC00, 0x1400 and 0x1C00 are just those bits combined) into the program. Retail stores all three, but he found no native warning light, screen tint, or sound attached to any of them. He checked the direct references to that flag field and found that the Force-bubble code tests a different bit (0x100); there was no equivalent test for 0x400, 0x800 or 0x1000 that would pick a warning effect. That reading is from the disassembly; he did not run a retail audiovisual test, which the in-game test above complements. He also noted what this finding already records from the shipped files: `force_warning.cog` sets the bits by rank, plays the cast animation, and prints string 38 on selection, with no threat scan, sound or tint, and `items.dat` gives bin 38 to Force Push. His read is that the names preserve the design for Warning Sense, but the retail code never "cashes them in for a danger cue."

**Evidence**

```
force_warning.cog header: FORCEPOWER Script - Warning Sense / Bin 38
//JK_TF_WARNINGON = 0x0400  //JK_TF_WARNINGLOW = 0x0800  //JK_TF_WARNINGHIGH = 0x1000
ranks 1-4: jkSetFlags 0x0400, 0x0C00, 0x1400, 0x1C00; stop_power: jkClearFlags 0x1C00
items.dat: f_push  38  ...  cog=force_push.cog   (no line points at force_warning.cog)
No other extracted JK or MotS cog reads 0x400, 0x800 or 0x1000
In-game test in the original MotS executable: flags reported back, no visible effect
Community modder DarkahnKiralv, MotS executable disassembly: flag field Thing+0x2B4; shared update at 0x51ADF6; Force-bubble tests 0x100 at 0x40F566; no equivalent test for 0x400, 0x800 or 0x1000; no retail audiovisual test
```

**Sources**

- No earlier source found. The script was already listed as unreferenced in [mots_unreferenced_assets.csv](https://github.com/Drumsin/jk-mots-unused-content/blob/main/references/mots_unreferenced_assets.csv) ([download](https://github.com/Drumsin/jk-mots-unused-content/raw/main/references/mots_unreferenced_assets.csv)).
- Community modder DarkahnKiralv independently checked the original Windows MotS executable and found no warning light, tint, or sound tied to the flags. [DarkahnKiralv's COG Workshop flag notes](https://richard-pemberton-research.darkahn.chatgpt.site/projects/jk-mots-cog-workshop/docs/FLAG_DISCOVERIES).

