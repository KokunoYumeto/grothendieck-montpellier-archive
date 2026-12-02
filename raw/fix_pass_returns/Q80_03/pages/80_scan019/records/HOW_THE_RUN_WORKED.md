# How the run worked: Q80_03_80_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_03_80_019

Page: cote 80, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:00:25 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-02 12:02:08 UTC  CROP  P01 P01_c01.jpg scan_box=607,157,999,278 size=700x216
2026-12-02 12:02:09 UTC  CROP  P01 P01_c02.jpg scan_box=504,330,1057,533 size=700x257
2026-12-02 12:02:09 UTC  CROP  P01 P01_c03.jpg scan_box=1069,381,1381,589 size=700x467
2026-12-02 12:02:09 UTC  CROP  P03 P03_c01.jpg scan_box=1192,589,1454,658 size=700x184
2026-12-02 12:02:09 UTC  CROP  P04 P04_c01.jpg scan_box=1433,616,1555,710 size=700x539
2026-12-02 12:02:09 UTC  CROP  P05 P05_c01.jpg scan_box=560,846,1085,951 size=700x140
2026-12-02 12:02:10 UTC  CROP  P07 P07_c01.jpg scan_box=279,956,802,1088 size=700x177
2026-12-02 12:02:10 UTC  CROP  P08 P08_c01.jpg scan_box=1201,926,1488,1008 size=700x200
2026-12-02 12:02:10 UTC  CROP  P09 P09_c01.jpg scan_box=1177,1044,1626,1149 size=700x164
2026-12-02 12:02:10 UTC  CROP  P10 P10_c01.jpg scan_box=638,1901,808,2002 size=700x416
2026-12-02 12:02:10 UTC  CROP  P11 P11_c01.jpg scan_box=747,1986,847,2053 size=700x469
2026-12-02 12:02:10 UTC  CROP  P14 P14_c01.jpg scan_box=1046,1998,1210,2108 size=700x470
2026-12-02 12:03:57 UTC  CROP  P01 P01_c04.jpg scan_box=793,455,900,538 size=700x543 on=G01
2026-12-02 12:04:46 UTC  READINGS  places=10 letters=20 seen_sha256=76e54b0d05dc571d026fcc589bb228118531321ed191f8c11ef1702234280b49
2026-12-02 12:09:22 UTC  APPLY  places=10 changed=6 page_sha256=47d3fe9a1b469eefd33fbba4659af041f4a740f56d1d309e0c6c2cfe0ce44f08 answers_sha256=5454b8dd2596c6db8d0a2bdafa3bd43d403eccd6d5e650f8fc206f99190fd32b unknown_commands=0
2026-12-02 12:09:22 UTC  DONE  all conditions hold
2026-12-02 12:10:53 UTC  DONE  all conditions hold
```
