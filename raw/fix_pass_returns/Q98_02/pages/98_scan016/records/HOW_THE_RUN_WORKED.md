# How the run worked: Q98_02_98_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_02_98_016

Page: cote 98, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:20:19 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-02 09:21:15 UTC  CROP  P02 P02_c01.jpg scan_box=809,133,1167,236 size=700x201
2026-12-02 09:21:15 UTC  CROP  P03 P03_c01.jpg scan_box=230,397,671,509 size=700x178
2026-12-02 09:21:16 UTC  CROP  P05 P05_c01.jpg scan_box=263,506,405,591 size=700x419
2026-12-02 09:21:17 UTC  CROP  P07 P07_c01.jpg scan_box=1361,513,1591,581 size=700x207
2026-12-02 09:21:18 UTC  CROP  P08 P08_c01.jpg scan_box=1184,704,1555,808 size=700x196
2026-12-02 09:21:19 UTC  CROP  P09 P09_c01.jpg scan_box=748,802,1047,898 size=700x225
2026-12-02 09:21:19 UTC  CROP  P11 P11_c01.jpg scan_box=620,1003,1261,1101 size=700x107
2026-12-02 09:21:20 UTC  CROP  P11 P11_c02.jpg scan_box=1308,992,1620,1100 size=700x242
2026-12-02 09:21:21 UTC  CROP  P12 P12_c01.jpg scan_box=248,1104,773,1189 size=700x113
2026-12-02 09:21:22 UTC  CROP  P13 P13_c01.jpg scan_box=641,1312,974,1398 size=700x181
2026-12-02 09:21:22 UTC  CROP  P14 P14_c01.jpg scan_box=417,1380,531,1470 size=700x553
2026-12-02 09:21:23 UTC  CROP  P15 P15_c01.jpg scan_box=838,1458,1025,1543 size=700x318
2026-12-02 09:21:24 UTC  CROP  P16 P16_c01.jpg scan_box=278,1660,498,1774 size=700x363
2026-12-02 09:21:25 UTC  CROP  P18 P18_c01.jpg scan_box=33,712,259,824 size=700x347 on=G03
2026-12-02 09:22:26 UTC  READINGS  places=13 letters=26 seen_sha256=04e92faf1940014532eaf77ff5dabe482c81d94f3b66647904fc2622850d2a30
2026-12-02 09:23:59 UTC  CROP  X01 X01_c01.jpg scan_box=1232,201,1361,289 size=700x478 on=G01
2026-12-02 09:25:24 UTC  APPLY  places=13 changed=6 page_sha256=7d6eb3a542dbbaf84ac741d6b06afc61ae400de147d6edbafbaf1e5c96515195 answers_sha256=2dbdded842fabfb9cb1a8d74463d0dc6d3c24c1a3e1442a5f3df130fb7faeed6 unknown_commands=0
2026-12-02 09:25:24 UTC  DONE  all conditions hold
2026-12-02 09:39:34 UTC  DONE  all conditions hold
```
