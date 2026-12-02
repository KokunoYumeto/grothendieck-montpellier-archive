# How the run worked: Q22_03_22_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_03_22_017

Page: cote 22, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:38 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=17
2026-12-02 08:39:33 UTC  CROP  P01 P01_c01.jpg scan_box=411,295,501,364 size=700x537
2026-12-02 08:39:34 UTC  CROP  P02 P02_c01.jpg scan_box=208,362,447,427 size=700x190
2026-12-02 08:39:34 UTC  CROP  P03 P03_c01.jpg scan_box=469,363,564,429 size=700x486
2026-12-02 08:39:34 UTC  CROP  P06 P06_c01.jpg scan_box=679,501,850,581 size=700x327
2026-12-02 08:39:34 UTC  CROP  P08 P08_c01.jpg scan_box=1023,884,1173,946 size=700x289
2026-12-02 08:39:34 UTC  CROP  P09 P09_c01.jpg scan_box=206,943,270,1013 size=640x700
2026-12-02 08:39:34 UTC  CROP  P10 P10_c01.jpg scan_box=284,1164,543,1226 size=700x168
2026-12-02 08:39:35 UTC  CROP  P11 P11_c01.jpg scan_box=832,1156,889,1224 size=587x700
2026-12-02 08:39:35 UTC  CROP  P12 P12_c01.jpg scan_box=941,1155,1000,1224 size=599x700
2026-12-02 08:39:35 UTC  CROP  P13 P13_c01.jpg scan_box=776,1300,837,1369 size=619x700
2026-12-02 08:39:35 UTC  CROP  P14 P14_c01.jpg scan_box=923,1301,980,1368 size=596x700
2026-12-02 08:39:35 UTC  CROP  P16 P16_c01.jpg scan_box=907,1351,1171,1446 size=700x252
2026-12-02 08:39:35 UTC  CROP  P17 P17_c01.jpg scan_box=209,1781,508,1877 size=700x225
2026-12-02 08:40:10 UTC  READINGS  places=13 letters=25 seen_sha256=699a792407d11b880b23755de89e9d17af7650eb8cbf52287da89b8862996fa8
2026-12-02 08:41:04 UTC  CROP  P16 P16_c02.jpg scan_box=1535,1346,1683,1407 size=700x289
2026-12-02 08:41:04 UTC  CROP  X01 X01_c01.jpg scan_box=560,304,803,355 size=700x147 on=G01
2026-12-02 08:42:04 UTC  APPLY  places=13 changed=9 page_sha256=a6424e22e3a291b255ebbdafc711a8d0182531fb90e1d553b6dd1b74eac99342 answers_sha256=34c8cd999198cb72c049bd67c61b273852615ec5407926321a1a3b26e7746847 unknown_commands=0
2026-12-02 08:42:04 UTC  DONE  all conditions hold
2026-12-02 09:21:38 UTC  DONE  all conditions hold
```
