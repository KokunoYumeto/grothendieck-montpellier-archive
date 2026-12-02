# How the run worked: Q156x3s_02_156-3_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_02_156-3_027

Page: cote 156-3, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:54:10 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=19
2026-12-02 15:55:15 UTC  CROP  P04 P04_c01.jpg scan_box=417,393,595,483 size=700x354
2026-12-02 15:55:15 UTC  CROP  P08 P08_c01.jpg scan_box=906,979,1330,1154 size=700x289
2026-12-02 15:55:15 UTC  CROP  P09 P09_c01.jpg scan_box=439,1379,831,1511 size=700x236
2026-12-02 15:55:15 UTC  CROP  P09 P09_c02.jpg scan_box=1405,1385,1595,1480 size=700x350
2026-12-02 15:55:15 UTC  CROP  P11 P11_c01.jpg scan_box=364,1652,758,1803 size=700x268
2026-12-02 15:55:16 UTC  CROP  P12 P12_c01.jpg scan_box=682,1727,1064,1837 size=700x202
2026-12-02 15:55:16 UTC  CROP  P13 P13_c01.jpg scan_box=279,1898,719,2002 size=700x165
2026-12-02 15:55:16 UTC  CROP  P16 P16_c01.jpg scan_box=1191,2035,1360,2131 size=700x398
2026-12-02 15:55:16 UTC  CROP  P17 P17_c01.jpg scan_box=1510,1978,1662,2115 size=700x631
2026-12-02 15:55:16 UTC  CROP  P20 P20_c01.jpg scan_box=1115,1550,1602,1800 size=700x359 on=G05
2026-12-02 15:55:16 UTC  CROP  P21 P21_c01.jpg scan_box=33,1632,345,1915 size=700x635
2026-12-02 15:56:48 UTC  READINGS  places=10 letters=11 seen_sha256=7c65745601986b6333ed2f745a789e7d526c0725a5c6a476427f09e6861ba3b0
2026-12-02 15:57:23 UTC  CROP  P12 P12_c02.jpg scan_box=828,1740,1016,1825 size=700x316
2026-12-02 15:58:46 UTC  APPLY  places=10 changed=4 page_sha256=754dd665817207a9e48c7f3ada6835ba021217ca161417b16b40c8ad25a6203d answers_sha256=1f71a41db66a7915c1c0c94280fcab913684edbe9fa1ee086a179be26b7e3fdd unknown_commands=0
2026-12-02 15:58:46 UTC  DONE  all conditions hold
```
