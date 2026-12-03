# How the run worked: Q156x7_11_156-7_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_11_156-7_062

Page: cote 156-7, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 12:05:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:58:28 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=16
2026-12-03 11:59:57 UTC  CROP  P01 P01_c01.jpg scan_box=374,257,443,341 size=575x700
2026-12-03 11:59:57 UTC  CROP  P02 P02_c01.jpg scan_box=923,262,1224,361 size=700x230
2026-12-03 11:59:58 UTC  CROP  P05 P05_c01.jpg scan_box=621,400,1110,507 size=700x153
2026-12-03 11:59:58 UTC  CROP  P07 P07_c01.jpg scan_box=255,799,348,905 size=614x700
2026-12-03 11:59:58 UTC  CROP  P08 P08_c01.jpg scan_box=710,745,1069,817 size=700x140
2026-12-03 11:59:58 UTC  CROP  P08 P08_c02.jpg scan_box=927,795,1117,965 size=700x626
2026-12-03 11:59:58 UTC  CROP  P08 P08_c03.jpg scan_box=433,901,774,981 size=700x164
2026-12-03 11:59:58 UTC  CROP  P09 P09_c01.jpg scan_box=616,1180,713,1248 size=700x491
2026-12-03 11:59:58 UTC  CROP  P10 P10_c01.jpg scan_box=831,1433,956,1505 size=700x403
2026-12-03 11:59:59 UTC  CROP  P12 P12_c01.jpg scan_box=267,1644,635,1724 size=700x152
2026-12-03 11:59:59 UTC  CROP  P13 P13_c01.jpg scan_box=428,1717,592,1802 size=700x363
2026-12-03 11:59:59 UTC  CROP  P14 P14_c01.jpg scan_box=667,1736,889,1861 size=700x394
2026-12-03 11:59:59 UTC  CROP  P15 P15_c01.jpg scan_box=299,1938,559,2190 size=700x678 on=page.jpg
2026-12-03 11:59:59 UTC  CROP  P16 P16_c01.jpg scan_box=716,2046,1271,2114 size=700x86
2026-12-03 11:59:59 UTC  CROP  P18 P18_c01.jpg scan_box=63,1387,475,1823 size=661x700 on=page.jpg
2026-12-03 12:00:00 UTC  CROP  P19 P19_c01.jpg scan_box=0,1782,503,2325 size=648x700 on=page.jpg
2026-12-03 12:00:00 UTC  CROP  P20 P20_c01.jpg scan_box=1122,1627,1662,1796 size=700x219 on=G04
2026-12-03 12:01:29 UTC  READINGS  places=15 letters=27 seen_sha256=1ea82a4626d8858a7c18f98a80f8d8282853c684ee52408eb75ad36c9cbc5a9a
2026-12-03 12:02:22 UTC  CROP  P19 P19_c02.jpg scan_box=1119,1628,1638,1788 size=700x216 on=G04
2026-12-03 12:02:22 UTC  CROP  P20 P20_c02.jpg scan_box=0,2002,519,2325 size=700x436 on=page.jpg
2026-12-03 12:02:23 UTC  CROP  P20 P20_c03.jpg scan_box=243,1850,670,2193 size=700x562 on=page.jpg
2026-12-03 12:03:35 UTC  CROP  P20 P20_c04.jpg scan_box=395,1579,654,1847 size=676x700 on=page.jpg
2026-12-03 12:05:04 UTC  APPLY  places=15 changed=6 page_sha256=9bd44ddc08fe7492e4a5fe5e8ff980c25d4110fb638f9b724facd3d7fe98696d answers_sha256=aa80ec5f2a56d8a8495209241db4eddb2652bb1372d77ec1f1b6c01fa30f0750 unknown_commands=0
2026-12-03 12:05:04 UTC  DONE  all conditions hold
```
