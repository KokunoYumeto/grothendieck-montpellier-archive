# How the run worked: Q156x4s_06_156-4_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_06_156-4_050

Page: cote 156-4, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:02 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=27
2026-12-02 15:43:20 UTC  CROP  P01 P01_c01.jpg scan_box=401,172,963,259 size=700x108
2026-12-02 15:43:21 UTC  CROP  P03 P03_c01.jpg scan_box=209,551,403,661 size=700x397
2026-12-02 15:43:21 UTC  CROP  P05 P05_c01.jpg scan_box=815,624,937,707 size=700x476
2026-12-02 15:43:21 UTC  CROP  P06 P06_c01.jpg scan_box=425,738,687,821 size=700x222
2026-12-02 15:43:21 UTC  CROP  P10 P10_c01.jpg scan_box=447,1215,644,1286 size=700x252
2026-12-02 15:43:21 UTC  CROP  P11 P11_c01.jpg scan_box=659,1202,869,1281 size=700x263
2026-12-02 15:43:22 UTC  CROP  P12 P12_c01.jpg scan_box=948,1186,1023,1255 size=700x644
2026-12-02 15:43:22 UTC  CROP  P13 P13_c01.jpg scan_box=1095,1176,1185,1244 size=700x529
2026-12-02 15:43:22 UTC  CROP  P14 P14_c01.jpg scan_box=370,1291,856,1376 size=700x122
2026-12-02 15:43:22 UTC  CROP  P15 P15_c01.jpg scan_box=1093,1246,1167,1329 size=624x700
2026-12-02 15:43:22 UTC  CROP  P16 P16_c01.jpg scan_box=1251,1238,1337,1317 size=700x643
2026-12-02 15:43:22 UTC  CROP  P17 P17_c01.jpg scan_box=986,1336,1153,1417 size=700x340
2026-12-02 15:43:22 UTC  CROP  P21 P21_c01.jpg scan_box=1278,1839,1662,1929 size=700x164
2026-12-02 15:43:23 UTC  CROP  P22 P22_c01.jpg scan_box=489,2052,593,2128 size=700x512
2026-12-02 15:43:23 UTC  CROP  P23 P23_c01.jpg scan_box=848,2048,947,2108 size=700x424
2026-12-02 15:43:23 UTC  CROP  P24 P24_c01.jpg scan_box=917,2088,1275,2161 size=700x143
2026-12-02 15:43:23 UTC  CROP  P28 P28_c01.jpg scan_box=1051,219,1659,353 size=700x154 on=G01
2026-12-02 15:44:26 UTC  READINGS  places=19 letters=29 seen_sha256=54fdfe634ef7c383ca5ef45852a48871d6e012a2120291173cee042358d30ddc
2026-12-02 15:45:56 UTC  CROP  P21 P21_c02.jpg scan_box=1041,1865,1269,1956 size=700x279
2026-12-02 15:45:56 UTC  CROP  P06 P06_c02.jpg scan_box=609,724,879,810 size=700x223
2026-12-02 15:45:56 UTC  CROP  X01 X01_c01.jpg scan_box=1189,684,1482,762 size=700x186 on=G02
2026-12-02 15:48:00 UTC  APPLY  places=19 changed=3 page_sha256=3480ab987dd1c8755777ed58a23ce833c5b63e7a67fb5e0552f984e0af95da6a answers_sha256=7f73eec20df6ce5ed4231f7cac3c71565d63b4dc9a99b8151dfba2129dc309a3 unknown_commands=0
2026-12-02 15:48:00 UTC  DONE  all conditions hold
```
