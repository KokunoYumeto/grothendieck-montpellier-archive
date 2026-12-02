# How the run worked: Q83_01_83_189

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_01_83_189

Page: cote 83, scan 189. Written by tools/done.py from out/progress.log, 2026-12-02 19:47:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:40:52 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=10
2026-12-02 19:41:52 UTC  CROP  P01 P01_c01.jpg scan_box=545,87,749,190 size=700x353
2026-12-02 19:41:53 UTC  CROP  P02 P02_c01.jpg scan_box=1486,87,1673,205 size=700x442
2026-12-02 19:41:54 UTC  CROP  P02 P02_c02.jpg scan_box=225,199,599,303 size=700x195
2026-12-02 19:41:55 UTC  CROP  P08 P08_c01.jpg scan_box=374,1183,785,1278 size=700x162
2026-12-02 19:41:56 UTC  CROP  P08 P08_c02.jpg scan_box=772,1173,1325,1273 size=700x127
2026-12-02 19:41:56 UTC  CROP  X01 X01_c01.jpg scan_box=1044,1499,1399,1609 size=700x217 on=G04
2026-12-02 19:43:14 UTC  READINGS  places=3 letters=6 seen_sha256=be4ed538c927215402b67439e121b961fe740130256bd7f0c2a9cb970f7e44cd
2026-12-02 19:46:14 UTC  CROP  P09 P09_c01.jpg scan_box=1356,1618,1672,1822 size=700x452 on=page.jpg
2026-12-02 19:47:26 UTC  APPLY  places=3 changed=2 page_sha256=df6f507e9754da9b09fa187bd4786a53bdbea014ec697a30143a799e558a91ea answers_sha256=b43c6159edd3f17629c8a7ba0d02bb8658573e50c0a018a075a8d9fb03127fbf unknown_commands=0
2026-12-02 19:47:27 UTC  DONE  all conditions hold
2026-12-02 19:47:50 UTC  DONE  all conditions hold
```
