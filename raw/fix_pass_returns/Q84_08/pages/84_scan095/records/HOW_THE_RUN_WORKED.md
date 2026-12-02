# How the run worked: Q84_08_84_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_08_84_095

Page: cote 84, scan 95. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:13 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=17
2026-12-02 11:45:35 UTC  CROP  P01 P01_c01.jpg scan_box=541,212,965,385 size=700x286
2026-12-02 11:45:35 UTC  CROP  P01 P01_c02.jpg scan_box=1287,204,1542,289 size=700x233
2026-12-02 11:45:35 UTC  CROP  P02 P02_c01.jpg scan_box=789,484,969,579 size=700x369
2026-12-02 11:45:36 UTC  CROP  P03 P03_c01.jpg scan_box=1012,453,1553,591 size=700x179
2026-12-02 11:45:36 UTC  CROP  P04 P04_c01.jpg scan_box=919,593,1027,694 size=700x655
2026-12-02 11:45:36 UTC  CROP  P05 P05_c01.jpg scan_box=220,759,473,849 size=700x249 on=G02
2026-12-02 11:45:36 UTC  CROP  P06 P06_c01.jpg scan_box=563,742,1175,914 size=700x197
2026-12-02 11:45:36 UTC  CROP  P06 P06_c02.jpg scan_box=1215,720,1609,903 size=700x325
2026-12-02 11:45:37 UTC  CROP  P07 P07_c01.jpg scan_box=541,967,1039,1134 size=700x235
2026-12-02 11:45:37 UTC  CROP  P07 P07_c02.jpg scan_box=1219,964,1524,1049 size=700x195
2026-12-02 11:45:37 UTC  CROP  P08 P08_c01.jpg scan_box=804,1191,1150,1316 size=700x253
2026-12-02 11:45:37 UTC  CROP  P09 P09_c01.jpg scan_box=684,1365,1009,1527 size=700x349
2026-12-02 11:45:37 UTC  CROP  P10 P10_c01.jpg scan_box=888,1483,1188,1577 size=700x219
2026-12-02 11:45:37 UTC  CROP  P11 P11_c01.jpg scan_box=526,1594,910,1735 size=700x257
2026-12-02 11:45:38 UTC  CROP  P12 P12_c01.jpg scan_box=532,1825,909,1954 size=700x240
2026-12-02 11:45:38 UTC  CROP  P13 P13_c01.jpg scan_box=213,1955,389,2029 size=700x294
2026-12-02 11:45:38 UTC  CROP  P14 P14_c01.jpg scan_box=619,1961,1119,2069 size=700x151
2026-12-02 11:45:38 UTC  CROP  P15 P15_c01.jpg scan_box=529,2069,1066,2180 size=700x145
2026-12-02 11:45:38 UTC  CROP  P16 P16_c01.jpg scan_box=169,2236,563,2329 size=700x165 on=G05
2026-12-02 11:45:38 UTC  CROP  P17 P17_c01.jpg scan_box=627,2241,860,2345 size=700x312
2026-12-02 11:45:39 UTC  CROP  P17 P17_c02.jpg scan_box=810,2236,1180,2323 size=700x165
2026-12-02 11:45:39 UTC  CROP  P18 P18_c01.jpg scan_box=1239,1530,1665,1670 size=700x230 on=G03
2026-12-02 11:47:26 UTC  READINGS  places=18 letters=36 seen_sha256=e12ff8c5c2eba49b88994623c61ab052477c8881ff0b4191acf0e70f69eeb2fc
2026-12-02 11:49:37 UTC  CROP  P08 P08_c02.jpg scan_box=497,1247,789,1327 size=700x192 on=G03
2026-12-02 11:49:37 UTC  CROP  P14 P14_c02.jpg scan_box=618,1991,735,2087 size=700x574
2026-12-02 11:49:37 UTC  CROP  P15 P15_c02.jpg scan_box=609,2075,736,2171 size=700x529
2026-12-02 11:52:30 UTC  APPLY  places=18 changed=12 page_sha256=4a4134fd7bfefcb244384d86f56ba950442f85a0e0cf343f9b15deded353b560 answers_sha256=257f837d18e908e908d7d837e1086daa2183d170ce6ff82328e9e6def2e3a9c9 unknown_commands=0
2026-12-02 11:52:30 UTC  DONE  all conditions hold
2026-12-02 12:05:23 UTC  DONE  all conditions hold
```
