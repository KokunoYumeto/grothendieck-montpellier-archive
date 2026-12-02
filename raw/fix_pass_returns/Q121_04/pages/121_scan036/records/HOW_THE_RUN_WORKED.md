# How the run worked: Q121_04_121_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_04_121_036

Page: cote 121, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:28:11 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=17
2026-12-02 11:29:00 UTC  CROP  P02 P02_c01.jpg scan_box=951,118,1359,182 size=700x110
2026-12-02 11:29:00 UTC  CROP  P03 P03_c01.jpg scan_box=1303,142,1593,209 size=700x162
2026-12-02 11:29:00 UTC  CROP  P05 P05_c01.jpg scan_box=239,444,443,503 size=700x202
2026-12-02 11:29:01 UTC  CROP  P06 P06_c01.jpg scan_box=833,485,1030,574 size=700x316
2026-12-02 11:29:01 UTC  CROP  P08 P08_c01.jpg scan_box=792,611,1271,726 size=700x168
2026-12-02 11:29:01 UTC  CROP  P09 P09_c01.jpg scan_box=285,830,382,877 size=700x339
2026-12-02 11:29:01 UTC  CROP  P10 P10_c01.jpg scan_box=675,1073,918,1152 size=700x228
2026-12-02 11:29:01 UTC  CROP  P11 P11_c01.jpg scan_box=1325,1449,1396,1558 size=456x700
2026-12-02 11:29:02 UTC  CROP  P12 P12_c01.jpg scan_box=742,1686,1466,1777 size=700x88
2026-12-02 11:29:02 UTC  CROP  P13 P13_c01.jpg scan_box=422,1980,693,2057 size=700x199
2026-12-02 11:29:02 UTC  CROP  P14 P14_c01.jpg scan_box=321,2058,601,2142 size=700x210
2026-12-02 11:29:48 UTC  READINGS  places=11 letters=20 seen_sha256=dcb2a6c11c7847657d54f2c2cdf62454e119bfc220ac4208242652a4ef126d47
2026-12-02 11:30:56 UTC  CROP  P12 P12_c02.jpg scan_box=1281,1670,1625,1768 size=700x199
2026-12-02 11:30:56 UTC  CROP  X01 X01_c01.jpg scan_box=638,2211,743,2262 size=700x340 on=G06
2026-12-02 11:32:12 UTC  APPLY  places=11 changed=6 page_sha256=d4ff4b09e25288f7be11f039be6e012313ae578fb8bd4762911d8c6774d99ee5 answers_sha256=bc7768ce0042ae6669078683dc283dee3af3e6be635c5df4161ecd70d2ab3e0d unknown_commands=0
2026-12-02 11:32:12 UTC  DONE  all conditions hold
2026-12-02 12:05:29 UTC  DONE  all conditions hold
```
