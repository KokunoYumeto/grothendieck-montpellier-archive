# How the run worked: Q138_06_138_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_06_138_035

Page: cote 138, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:35 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=21
2026-12-02 11:59:37 UTC  CROP  P02 P02_c01.jpg scan_box=447,118,634,242 size=700x464
2026-12-02 11:59:37 UTC  CROP  P02 P02_c02.jpg scan_box=649,118,1020,236 size=700x223
2026-12-02 11:59:38 UTC  CROP  P03 P03_c01.jpg scan_box=231,148,345,253 size=700x645
2026-12-02 11:59:38 UTC  CROP  P04 P04_c01.jpg scan_box=35,270,129,378 size=609x700
2026-12-02 11:59:38 UTC  CROP  P05 P05_c01.jpg scan_box=273,357,391,458 size=700x599
2026-12-02 11:59:38 UTC  CROP  P07 P07_c01.jpg scan_box=1186,366,1265,433 size=700x594
2026-12-02 11:59:38 UTC  CROP  P08 P08_c01.jpg scan_box=1268,373,1351,443 size=700x590
2026-12-02 11:59:38 UTC  CROP  P09 P09_c01.jpg scan_box=1351,353,1596,444 size=700x260
2026-12-02 11:59:39 UTC  CROP  P10 P10_c01.jpg scan_box=553,476,849,573 size=700x229
2026-12-02 11:59:39 UTC  CROP  P13 P13_c01.jpg scan_box=398,559,729,654 size=700x201
2026-12-02 11:59:39 UTC  CROP  P14 P14_c01.jpg scan_box=384,654,835,699 size=700x70
2026-12-02 11:59:39 UTC  CROP  P15 P15_c01.jpg scan_box=420,810,593,919 size=700x441
2026-12-02 11:59:39 UTC  CROP  P15 P15_c02.jpg scan_box=708,793,1119,907 size=700x194
2026-12-02 11:59:39 UTC  CROP  P15 P15_c03.jpg scan_box=677,931,1061,1054 size=700x224
2026-12-02 11:59:40 UTC  CROP  P16 P16_c01.jpg scan_box=434,1129,697,1257 size=700x341
2026-12-02 11:59:40 UTC  CROP  P17 P17_c01.jpg scan_box=552,1275,931,1415 size=700x259
2026-12-02 11:59:40 UTC  CROP  P17 P17_c02.jpg scan_box=954,1280,1203,1417 size=700x385
2026-12-02 11:59:40 UTC  CROP  P18 P18_c01.jpg scan_box=237,1621,388,1744 size=700x570
2026-12-02 11:59:40 UTC  CROP  P20 P20_c01.jpg scan_box=888,1732,1008,1846 size=700x665
2026-12-02 11:59:40 UTC  CROP  P22 P22_c01.jpg scan_box=515,1903,688,1984 size=700x328
2026-12-02 11:59:40 UTC  CROP  P23 P23_c01.jpg scan_box=604,1983,790,2096 size=700x425
2026-12-02 11:59:41 UTC  CROP  P23 P23_c02.jpg scan_box=849,1981,1147,2104 size=700x289
2026-12-02 11:59:41 UTC  CROP  P25 P25_c01.jpg scan_box=633,2235,941,2345 size=700x250
2026-12-02 11:59:41 UTC  CROP  P25 P25_c02.jpg scan_box=1028,2232,1297,2332 size=700x260
2026-12-02 11:59:41 UTC  CROP  P25 P25_c03.jpg scan_box=1308,2234,1663,2343 size=700x215
2026-12-02 12:01:35 UTC  READINGS  places=21 letters=42 seen_sha256=143c31f38cae8a336e98eaec1618740ac95db5150717892c5e3dfa9745f06d61
2026-12-02 12:04:12 UTC  CROP  X01 X01_c01.jpg scan_box=1175,1874,1276,1954 size=700x554 on=G05
2026-12-02 12:06:55 UTC  READINGS  places=21 letters=42 seen_sha256=545b9d741420a8b0847e82e59a9228dc6360f6ad35196ab0c94d8374e06f34ce
2026-12-02 12:09:04 UTC  APPLY  places=21 changed=12 page_sha256=095f22335a24581fd0d0f544e0783827566b726abda4688e9881cf06321364ca answers_sha256=7fe93bb0246a070d4a67962bd9587ef6b8f8db26dd1b6c992284dbc214bbfcd1 unknown_commands=0
2026-12-02 12:09:05 UTC  DONE  all conditions hold
2026-12-02 12:11:08 UTC  APPLY  places=21 changed=12 page_sha256=095f22335a24581fd0d0f544e0783827566b726abda4688e9881cf06321364ca answers_sha256=7fe93bb0246a070d4a67962bd9587ef6b8f8db26dd1b6c992284dbc214bbfcd1 unknown_commands=0
2026-12-02 12:11:09 UTC  DONE  all conditions hold
2026-12-02 12:11:53 UTC  DONE  all conditions hold
```
