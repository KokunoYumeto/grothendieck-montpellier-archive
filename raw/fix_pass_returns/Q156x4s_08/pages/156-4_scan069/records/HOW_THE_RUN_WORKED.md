# How the run worked: Q156x4s_08_156-4_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_08_156-4_069

Page: cote 156-4, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: P08 (none (G01 x0.90)), P10 (none (G03 x0.77)).

## The log

```
2026-12-02 15:43:03 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=7
2026-12-02 15:44:26 UTC  CROP  P06 P06_c01.jpg scan_box=341,439,511,511 size=700x296
2026-12-02 15:44:26 UTC  CROP  P07 P07_c01.jpg scan_box=1006,380,1424,483 size=700x172
2026-12-02 15:44:27 UTC  CROP  P09 P09_c01.jpg scan_box=350,661,840,776 size=700x164
2026-12-02 15:44:27 UTC  CROP  P12 P12_c01.jpg scan_box=1068,1225,1269,1308 size=700x289
2026-12-02 15:44:27 UTC  CROP  P13 P13_c01.jpg scan_box=718,1278,850,1372 size=700x498
2026-12-02 15:44:27 UTC  CROP  P15 P15_c01.jpg scan_box=552,1686,956,1803 size=700x203
2026-12-02 15:44:27 UTC  CROP  P15 P15_c02.jpg scan_box=957,1671,1390,1792 size=700x196
2026-12-02 15:44:27 UTC  CROP  P15 P15_c03.jpg scan_box=1385,1652,1664,1772 size=700x301
2026-12-02 15:44:28 UTC  CROP  P16 P16_c01.jpg scan_box=135,1975,801,2183 size=700x219 on=page.jpg
2026-12-02 15:44:28 UTC  CROP  P17 P17_c01.jpg scan_box=80,979,441,1333 size=700x686
2026-12-02 15:45:54 UTC  CROP  P16 P16_c02.jpg scan_box=370,1884,813,2103 size=700x346 on=page.jpg
2026-12-02 15:45:54 UTC  CROP  P17 P17_c02.jpg scan_box=188,524,440,821 size=594x700
2026-12-02 15:46:45 UTC  READINGS  places=10 letters=10 seen_sha256=d198aab3019fbfa0cc84f30a0a4a29809c2dee7efedadbd04be3ce669222c7ec
2026-12-02 15:47:54 UTC  CROP  P17 P17_c03.jpg scan_box=3,1023,562,1633 size=641x700 on=page.jpg
2026-12-02 15:49:52 UTC  APPLY  places=10 changed=9 page_sha256=a0575df6e73bf81e925308ecbda0a452b3b3e1ab308e74cda4dd413ac74ca02f answers_sha256=d4e15f43c0e07dbd74bfdef15ae60d441631abcdc76ce27c58716d83200f55f5 unknown_commands=0
2026-12-02 15:49:53 UTC  DONE  all conditions hold
```
