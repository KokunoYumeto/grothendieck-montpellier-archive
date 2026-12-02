# How the run worked: Q127_03_127_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_03_127_017

Page: cote 127, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:05 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=24
2026-12-02 12:34:38 UTC  CROP  P01 P01_c01.jpg scan_box=157,92,264,150 size=700x379
2026-12-02 12:34:38 UTC  CROP  P07 P07_c01.jpg scan_box=422,390,503,454 size=700x553
2026-12-02 12:34:38 UTC  CROP  P13 P13_c01.jpg scan_box=258,557,357,646 size=700x629
2026-12-02 12:34:38 UTC  CROP  P16 P16_c01.jpg scan_box=785,830,906,922 size=700x532
2026-12-02 12:34:38 UTC  CROP  P16 P16_c02.jpg scan_box=1051,831,1322,920 size=700x230
2026-12-02 12:34:38 UTC  CROP  P17 P17_c01.jpg scan_box=643,1015,753,1081 size=700x420
2026-12-02 12:34:39 UTC  CROP  P19 P19_c01.jpg scan_box=841,1124,924,1210 size=676x700
2026-12-02 12:34:39 UTC  CROP  P19 P19_c02.jpg scan_box=1077,962,1138,1031 size=619x700
2026-12-02 12:34:39 UTC  CROP  P23 P23_c01.jpg scan_box=1155,1227,1233,1308 size=674x700
2026-12-02 12:34:39 UTC  CROP  P24 P24_c01.jpg scan_box=369,1431,528,1518 size=700x383
2026-12-02 12:35:51 UTC  CROP  X01 X01_c01.jpg scan_box=936,188,1458,266 size=700x105 on=G01
2026-12-02 12:36:32 UTC  READINGS  places=8 letters=8 seen_sha256=84638b048a2642355e9b038e3bf58ae3bf320e173a9065c81dc93e450e03ebd0
2026-12-02 12:38:57 UTC  APPLY  places=8 changed=6 page_sha256=6ac252e54a017bdb8711c9aa554ae3a9f801740cba733e1e7e7269d0e12374e4 answers_sha256=cd1885797e88201a3f41ff767c101fba82569e346b9315eb96b60707160e8872 unknown_commands=0
2026-12-02 12:38:57 UTC  DONE  all conditions hold
2026-12-02 12:44:45 UTC  DONE  all conditions hold
2026-12-02 12:48:07 UTC  DONE  all conditions hold
```
