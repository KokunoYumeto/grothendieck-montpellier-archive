# How the run worked: Q67_13_67_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_13_67_074

Page: cote 67, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:18 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=13
2026-12-02 09:27:53 UTC  CROP  P02 P02_c01.jpg scan_box=630,389,924,495 size=700x252
2026-12-02 09:27:53 UTC  CROP  X01 X01_c01.jpg scan_box=1434,307,1511,382 size=700x682 on=G01
2026-12-02 09:27:53 UTC  CROP  P04 P04_c01.jpg scan_box=1329,1350,1665,1468 size=700x246
2026-12-02 09:27:53 UTC  CROP  P05 P05_c01.jpg scan_box=1009,1448,1673,1508 size=700x63
2026-12-02 09:27:53 UTC  CROP  P06 P06_c01.jpg scan_box=433,1623,694,1739 size=700x311
2026-12-02 09:27:53 UTC  CROP  P07 P07_c01.jpg scan_box=881,1527,1289,1639 size=700x192
2026-12-02 09:27:53 UTC  CROP  P08 P08_c01.jpg scan_box=190,1726,396,1826 size=700x340 on=M01
2026-12-02 09:27:54 UTC  CROP  P09 P09_c01.jpg scan_box=795,1651,1488,1785 size=700x135
2026-12-02 09:27:54 UTC  CROP  P11 P11_c01.jpg scan_box=1269,1857,1382,1924 size=700x415
2026-12-02 09:27:54 UTC  CROP  P13 P13_c01.jpg scan_box=1042,2012,1331,2134 size=700x296
2026-12-02 09:27:54 UTC  CROP  P14 P14_c01.jpg scan_box=135,859,362,1059 size=700x617 on=page.jpg
2026-12-02 09:27:54 UTC  CROP  P16 P16_c01.jpg scan_box=19,1604,367,1840 size=700x475
2026-12-02 09:29:10 UTC  READINGS  places=11 letters=22 seen_sha256=bc54288987595030dbc8a438f9a10170df13ac2801511cdb54f2414ad7bcda16
2026-12-02 09:30:41 UTC  CROP  P05 P05_c02.jpg scan_box=1169,1453,1678,1529 size=700x105
2026-12-02 09:30:41 UTC  CROP  X02 X02_c01.jpg scan_box=1054,1164,1449,1268 size=700x184 on=G02
2026-12-02 09:32:16 UTC  APPLY  places=11 changed=6 page_sha256=bb5097b8403ce69a94c71e1455fe4e7f007ed0e676d2c43f8c18ff94af0f97d8 answers_sha256=26d969b4332c89e28203386099c003197e1f0717795728346e1601beb88bc73c unknown_commands=0
2026-12-02 09:32:16 UTC  DONE  all conditions hold
2026-12-02 09:48:02 UTC  DONE  all conditions hold
```
