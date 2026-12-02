# How the run worked: P79_26_79_249

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_26_79_249

Page: cote 79, scan 249. Written by tools/done.py from out/progress.log, 2026-12-02 08:21:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:22 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=20
2026-12-01 18:43:30 UTC  CROP  P01 P01_c01.jpg scan_box=715,55,916,141 size=700x300
2026-12-01 18:43:31 UTC  CROP  P02 P02_c01.jpg scan_box=306,152,439,231 size=700x416
2026-12-01 18:43:31 UTC  CROP  P03 P03_c01.jpg scan_box=565,326,683,405 size=700x469
2026-12-01 18:43:31 UTC  CROP  P05 P05_c01.jpg scan_box=502,507,817,591 size=700x187
2026-12-01 18:43:32 UTC  CROP  P06 P06_c01.jpg scan_box=1514,426,1600,509 size=700x676
2026-12-01 18:43:32 UTC  CROP  P10 P10_c01.jpg scan_box=716,852,1279,999 size=700x183
2026-12-01 18:43:32 UTC  CROP  P10 P10_c02.jpg scan_box=1524,813,1672,999 size=557x700
2026-12-01 18:43:33 UTC  CROP  P10 P10_c03.jpg scan_box=1127,944,1609,1060 size=700x168
2026-12-01 18:43:34 UTC  CROP  P10 P10_c04.jpg scan_box=901,1106,1352,1262 size=700x242
2026-12-01 18:43:35 UTC  CROP  P11 P11_c01.jpg scan_box=1091,1603,1209,1699 size=700x569
2026-12-01 18:43:36 UTC  CROP  P12 P12_c01.jpg scan_box=905,1744,1037,1831 size=700x461
2026-12-01 18:43:37 UTC  CROP  P13 P13_c01.jpg scan_box=771,1850,866,1926 size=700x560
2026-12-01 18:43:37 UTC  CROP  P14 P14_c01.jpg scan_box=983,1829,1214,1928 size=700x300
2026-12-01 18:43:38 UTC  CROP  P15 P15_c01.jpg scan_box=541,1918,1220,2050 size=700x136
2026-12-01 18:43:38 UTC  CROP  P16 P16_c01.jpg scan_box=511,2054,715,2193 size=700x477
2026-12-01 18:43:38 UTC  CROP  P16 P16_c02.jpg scan_box=726,2089,917,2196 size=700x392
2026-12-01 18:43:39 UTC  CROP  P16 P16_c03.jpg scan_box=1355,2050,1661,2170 size=700x275
2026-12-01 18:43:39 UTC  CROP  P17 P17_c01.jpg scan_box=701,2167,839,2260 size=700x472
2026-12-01 18:43:39 UTC  CROP  P18 P18_c01.jpg scan_box=1142,2108,1510,2172 size=700x122
2026-12-01 18:43:39 UTC  CROP  P19 P19_c01.jpg scan_box=1156,2197,1346,2297 size=700x368
2026-12-01 18:43:40 UTC  CROP  P20 P20_c01.jpg scan_box=1500,2181,1655,2269 size=700x397
2026-12-02 08:17:09 UTC  READINGS  places=19 letters=35 seen_sha256=e59c425059539d791420e850d8d20336eb976a8c744f20e6052d520cdf3dee78
2026-12-02 08:20:25 UTC  APPLY  places=19 changed=7 page_sha256=8deb0116a95fa8f2055d943cc96a8a8221a3e9126f49ef4a52dfa7f79f6a461b answers_sha256=9798d3cb1b3d26dc5f1b2e36be0e4da872ec599d51dc1a3160f6b329bc21141d unknown_commands=0
2026-12-02 08:20:25 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:21:53 UTC  APPLY  places=19 changed=7 page_sha256=8deb0116a95fa8f2055d943cc96a8a8221a3e9126f49ef4a52dfa7f79f6a461b answers_sha256=de114683ee262e7761f027377ff5bd9e921107fc63d4ca6f2e78e26e939acc47 unknown_commands=0
2026-12-02 08:21:54 UTC  DONE  all conditions hold
```
