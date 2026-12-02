# How the run worked: P79_28_79_261

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_28_79_261

Page: cote 79, scan 261. Written by tools/done.py from out/progress.log, 2026-12-02 08:36:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:34 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-02 08:20:32 UTC  CROP  P02 P02_c01.jpg scan_box=1446,70,1569,162 size=700x524
2026-12-02 08:20:32 UTC  CROP  P03 P03_c01.jpg scan_box=476,167,603,235 size=700x375
2026-12-02 08:20:32 UTC  CROP  P04 P04_c01.jpg scan_box=1312,139,1612,242 size=700x240
2026-12-02 08:20:33 UTC  CROP  P05 P05_c01.jpg scan_box=452,244,763,340 size=700x216
2026-12-02 08:20:33 UTC  CROP  P07 P07_c01.jpg scan_box=1508,232,1629,320 size=700x509
2026-12-02 08:20:33 UTC  CROP  P07 P07_c02.jpg scan_box=906,402,1158,481 size=700x219
2026-12-02 08:20:33 UTC  CROP  P09 P09_c01.jpg scan_box=668,585,1095,692 size=700x175
2026-12-02 08:20:33 UTC  CROP  P09 P09_c02.jpg scan_box=1269,553,1536,662 size=700x286
2026-12-02 08:20:33 UTC  CROP  P10 P10_c01.jpg scan_box=864,819,1002,908 size=700x451
2026-12-02 08:20:33 UTC  CROP  P11 P11_c01.jpg scan_box=724,1105,916,1269 size=700x598
2026-12-02 08:20:34 UTC  CROP  P11 P11_c02.jpg scan_box=881,1082,1253,1183 size=700x190
2026-12-02 08:20:34 UTC  CROP  P12 P12_c01.jpg scan_box=817,1302,1049,1418 size=700x350
2026-12-02 08:20:34 UTC  CROP  P13 P13_c01.jpg scan_box=788,1531,887,1614 size=700x587
2026-12-02 08:20:34 UTC  CROP  P14 P14_c01.jpg scan_box=896,1481,1202,1581 size=700x229
2026-12-02 08:20:34 UTC  CROP  P16 P16_c01.jpg scan_box=1446,2129,1578,2257 size=700x679
2026-12-02 08:21:48 UTC  READINGS  places=12 letters=21 seen_sha256=019c531d91e907f4f66c4752e55e9054ee37a97a3db3ca51b06e19a6ac53929d
2026-12-02 08:22:47 UTC  CROP  P05 P05_c02.jpg scan_box=1455,310,1625,408 size=700x404
2026-12-02 08:23:49 UTC  APPLY  places=12 changed=8 page_sha256=dd51c1b0737d1ed38ce8c2e882d1f4f31c7f4b8cbebd3faa3f40e299887e9128 answers_sha256=07fac6fbe07df42005ff1dbe921c9957d401f59b6a78cee1006173b42bef3ad9 unknown_commands=0
2026-12-02 08:23:50 UTC  DONE  all conditions hold
2026-12-02 08:36:59 UTC  DONE  all conditions hold
```
