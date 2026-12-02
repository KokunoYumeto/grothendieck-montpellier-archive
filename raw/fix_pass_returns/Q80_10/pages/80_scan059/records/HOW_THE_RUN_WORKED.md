# How the run worked: Q80_10_80_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_10_80_059

Page: cote 80, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 13:38:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:02 UTC  PLACES  places=8 pictures=1 his=0 placed_by_map=1
2026-12-02 12:56:53 UTC  CROP  P01 P01_c01.jpg scan_box=132,231,182,280 size=700x686 on=page.jpg
2026-12-02 12:56:54 UTC  CROP  P02 P02_c01.jpg scan_box=340,91,375,135 size=557x700 on=page.jpg
2026-12-02 12:56:54 UTC  CROP  P03 P03_c01.jpg scan_box=378,85,421,151 size=456x700 on=page.jpg
2026-12-02 12:56:54 UTC  CROP  P04 P04_c01.jpg scan_box=420,142,465,186 size=700x684 on=page.jpg
2026-12-02 12:56:55 UTC  CROP  P05 P05_c01.jpg scan_box=280,195,320,238 size=651x700 on=page.jpg
2026-12-02 12:56:56 UTC  CROP  P06 P06_c01.jpg scan_box=278,315,327,364 size=700x700 on=page.jpg
2026-12-02 12:56:56 UTC  CROP  P07 P07_c01.jpg scan_box=610,38,656,85 size=685x700 on=page.jpg
2026-12-02 12:56:56 UTC  CROP  P08 P08_c01.jpg scan_box=535,424,842,478 size=700x123 on=G01
2026-12-02 12:56:57 UTC  CROP  P08 P08_c02.jpg scan_box=537,470,843,543 size=700x167 on=G01
2026-12-02 12:57:48 UTC  READINGS  places=8 letters=16 seen_sha256=e48588213a24bf6cd898f265fe7a9a3e7be2a0b25ef24df246d8b63d2c444fd8
2026-12-02 12:58:27 UTC  CROP  P08 P08_c03.jpg scan_box=768,470,842,540 size=700x662 on=G01
2026-12-02 12:59:22 UTC  APPLY  places=8 changed=1 page_sha256=5a1202e8469445db36e8dc09aab60f0558bb044b6b8f45c1f88a014932aee5f6 answers_sha256=e225eddfd23c97b5c4a647b2885c5a88cecf91d9ab21eb33c6ed165690f2ae1b unknown_commands=0
2026-12-02 12:59:22 UTC  DONE  all conditions hold
2026-12-02 13:38:08 UTC  DONE  all conditions hold
```
