# How the run worked: Q134x2_25_134-2_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_25_134-2_109

Page: cote 134-2, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:11:25 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=29
2026-12-02 13:12:14 UTC  CROP  P01 P01_c01.jpg scan_box=0,99,108,203 size=700x674 on=page.jpg
2026-12-02 13:12:15 UTC  CROP  P02 P02_c01.jpg scan_box=827,305,1001,357 size=700x209
2026-12-02 13:12:15 UTC  CROP  P03 P03_c01.jpg scan_box=1546,362,1627,414 size=700x449
2026-12-02 13:12:15 UTC  CROP  P06 P06_c01.jpg scan_box=1177,518,1279,571 size=700x364
2026-12-02 13:12:15 UTC  CROP  P18 P18_c01.jpg scan_box=1344,1427,1549,1478 size=700x174
2026-12-02 13:12:16 UTC  CROP  P21 P21_c01.jpg scan_box=1500,1716,1571,1772 size=700x552
2026-12-02 13:12:16 UTC  CROP  P22 P22_c01.jpg scan_box=715,1762,828,1808 size=700x285
2026-12-02 13:12:16 UTC  CROP  P25 P25_c01.jpg scan_box=1183,1869,1323,1920 size=700x255
2026-12-02 13:12:16 UTC  CROP  P26 P26_c01.jpg scan_box=517,1911,579,1977 size=658x700
2026-12-02 13:12:16 UTC  CROP  P28 P28_c01.jpg scan_box=887,2121,1058,2179 size=700x237
2026-12-02 13:13:43 UTC  READINGS  places=10 letters=10 seen_sha256=9a16d5178d0f22ce3e19558fbdb6e6ed445f1c483a576374cb4db2bf187797cc
2026-12-02 13:15:07 UTC  CROP  X01 X01_c01.jpg scan_box=838,198,1163,262 size=700x138 on=G01
2026-12-02 13:15:07 UTC  CROP  X02 X02_c01.jpg scan_box=619,989,819,1045 size=700x196 on=G04
2026-12-02 13:17:02 UTC  APPLY  places=10 changed=11 page_sha256=0712bf0e41f58f682bdabe4e1220563a91b3fc8e45062bc894b76e00c9550747 answers_sha256=5b4301247b6faabe0fc391e03e5176856336df72ce2b9d7d8ba1ec81df7c19f0 unknown_commands=0
2026-12-02 13:17:02 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  DONE  all conditions hold
```
