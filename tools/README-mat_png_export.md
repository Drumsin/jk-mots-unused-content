# mat_png_export.py

Re-export stock Jedi Knight and Mysteries of the Sith `.mat` files to PNG, using the colormap each material is really used with, instead of the placeholder `dflt.cmp`.

This is the November 2026 tool used for the texture images in this catalogue. It needs Python 3, NumPy and Pillow. It does not depend on the rest of this repository.

## Reference folder

Point it at an extracted game-data tree with these folders (names are lowercase here; the script matches case-insensitively where it can):

```
<Reference>/
  mat/<game>/*.mat          and mat/<game>/3do/*.mat
  cmp/<game>/*.cmp
  jkl/<game>/**/*.jkl
  3do/<game>/*.3do
  spr/<game>/*.spr
  par/<game>/*.par
  misc/<game>/*.dat, *.per
  cog/<archive>/*.cog
```

`<game>` is `jk` or `mots`. MotS extras the script also reads, if you put them in place: `jkl/mots/cutscenes.goo` (from `Resource\VIDEO\CUTSCENES.ZIP`) and `jkl/mots/UNSUPPORTED.ZIP/S6L1.jkl` (from `Resource\VIDEO\UNSUPPORTED.ZIP`), with their cogs under `cog/`.

## Usage

```
python mat_png_export.py <Reference dir> <out mat_png dir>
```

The output is one PNG per material (or one per cell) plus `mat_png_index.csv`. The `cmp_source` column records how the colormap was chosen: `level`, `other-game level`, `sibling …`, `previous export`, `best fit`, or `by eye`. The built-in `BY_EYE` table is for leftovers no level loads, notably the six `13sky*` materials → JK `12escape.cmp`. The script never uses `dflt.cmp` as a fallback.
