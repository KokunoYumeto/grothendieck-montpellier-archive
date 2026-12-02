# How the run worked: Q67_02_67_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_02_67_013

Page: cote 67, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:42 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=7
2026-12-02 12:43:17 UTC  CROP  P01 P01_c01.jpg scan_box=1132,21,1237,91 size=700x467 on=G02
2026-12-02 12:43:18 UTC  CROP  P02 P02_c01.jpg scan_box=556,60,900,114 size=700x110
2026-12-02 12:43:18 UTC  CROP  P03 P03_c01.jpg scan_box=488,194,1177,484 size=700x295
2026-12-02 12:43:18 UTC  CROP  P03 P03_c02.jpg scan_box=299,502,989,825 size=700x328
2026-12-02 12:43:18 UTC  CROP  P03 P03_c03.jpg scan_box=59,819,861,1215 size=700x346
2026-12-02 12:43:18 UTC  CROP  P03 P03_c04.jpg scan_box=98,1274,914,1494 size=700x189
2026-12-02 12:43:19 UTC  CROP  P04 P04_c01.jpg scan_box=212,1492,632,1600 size=700x180
2026-12-02 12:43:19 UTC  CROP  P04 P04_c02.jpg scan_box=670,1483,1166,1599 size=700x164
2026-12-02 12:43:19 UTC  CROP  P05 P05_c01.jpg scan_box=51,1573,135,1684 size=530x700
2026-12-02 12:43:19 UTC  CROP  P06 P06_c01.jpg scan_box=723,1603,943,1662 size=700x188
2026-12-02 12:43:19 UTC  CROP  P07 P07_c01.jpg scan_box=875,1600,1204,1713 size=700x240
2026-12-02 12:43:20 UTC  CROP  P08 P08_c01.jpg scan_box=714,1642,804,1698 size=700x436
2026-12-02 12:43:20 UTC  CROP  P09 P09_c01.jpg scan_box=1143,1090,1257,1490 size=200x700 on=G02
2026-12-02 12:45:03 UTC  READINGS  places=10 letters=17 seen_sha256=83e840e8473f70cc769b5c6a478d3d349cfe9f81c54eba3150a90bcd568e39ff
2026-12-02 12:47:20 UTC  CROP  P11 P11_c01.jpg scan_box=630,660,989,726 size=700x129 on=G02
2026-12-02 12:50:28 UTC  APPLY  places=10 changed=8 page_sha256=acb8f996a834f47ce78b6e78167dfe31434a69589cc00bdac4873081fc89d192 answers_sha256=bdc848b057278ebc687befb888ad8665cb39e343afee2eff4bbc758d00a19093 unknown_commands=0
2026-12-02 12:50:28 UTC  DONE  all conditions hold
2026-12-02 13:02:54 UTC  APPLY  places=10 changed=8 page_sha256=acb8f996a834f47ce78b6e78167dfe31434a69589cc00bdac4873081fc89d192 answers_sha256=adc8615c6ce5e46c7527b21f5b63e0a26625c0f9a09bc06c633e8db1c664748a unknown_commands=0
2026-12-02 13:02:54 UTC  DONE  all conditions hold
2026-12-02 13:05:00 UTC  DONE  all conditions hold
```
