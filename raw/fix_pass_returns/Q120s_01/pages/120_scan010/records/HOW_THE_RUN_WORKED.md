# How the run worked: Q120s_01_120_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q120s_01_120_010

Page: cote 120, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 16:38:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:28:33 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=14
2026-12-02 16:28:57 UTC  CROP  P01 P01_c01.jpg scan_box=441,172,667,259 size=700x269
2026-12-02 16:28:57 UTC  CROP  P02 P02_c01.jpg scan_box=553,262,856,379 size=700x270
2026-12-02 16:28:57 UTC  CROP  P04 P04_c01.jpg scan_box=614,672,814,772 size=700x350
2026-12-02 16:28:57 UTC  CROP  P13 P13_c01.jpg scan_box=490,1964,639,2078 size=700x536
2026-12-02 16:28:57 UTC  CROP  P14 P14_c01.jpg scan_box=1080,2145,1274,2285 size=700x505
2026-12-02 16:28:57 UTC  CROP  P12 P12_c01.jpg scan_box=692,1747,828,1856 size=700x561 on=G03
2026-12-02 16:28:58 UTC  CROP  X01 X01_c01.jpg scan_box=400,2082,575,2175 size=700x372 on=G04
2026-12-02 16:29:38 UTC  CROP  X02 X02_c01.jpg scan_box=446,1388,674,1465 size=700x236 on=G03
2026-12-02 16:29:56 UTC  READINGS  places=5 letters=7 seen_sha256=03d02410a8e1ba31e8a41630623ee3278f139b7c009026126e6834575aa8ac0e
2026-12-02 16:31:10 UTC  APPLY  places=5 changed=4 page_sha256=9641d997aeef909142be35436c3e00f4752db8db0e620aa7fa7292a09500a013 answers_sha256=13767e507e077e945b67dc9e546d48dcda3b2c6da7b61336380fd322cf903fe7 unknown_commands=0
2026-12-02 16:31:10 UTC  DONE  all conditions hold
2026-12-02 16:38:55 UTC  DONE  all conditions hold
```
