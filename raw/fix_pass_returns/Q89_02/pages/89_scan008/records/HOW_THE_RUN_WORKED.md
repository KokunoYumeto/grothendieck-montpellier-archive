# How the run worked: Q89_02_89_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_02_89_008

Page: cote 89, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:16:08 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=19
2026-12-02 12:17:24 UTC  CROP  P01 P01_c01.jpg scan_box=527,171,837,265 size=700x212
2026-12-02 12:17:24 UTC  CROP  P02 P02_c01.jpg scan_box=458,255,620,379 size=700x536
2026-12-02 12:17:24 UTC  CROP  P03 P03_c01.jpg scan_box=1215,327,1289,392 size=700x615
2026-12-02 12:17:24 UTC  CROP  P05 P05_c01.jpg scan_box=1141,408,1228,479 size=700x571
2026-12-02 12:17:24 UTC  CROP  P06 P06_c01.jpg scan_box=832,510,955,671 size=535x700
2026-12-02 12:17:25 UTC  CROP  P07 P07_c01.jpg scan_box=337,773,633,943 size=700x402
2026-12-02 12:17:25 UTC  CROP  P07 P07_c02.jpg scan_box=1010,765,1266,1000 size=700x643
2026-12-02 12:17:25 UTC  CROP  P10 P10_c01.jpg scan_box=1064,1265,1214,1394 size=700x602
2026-12-02 12:17:25 UTC  CROP  P11 P11_c01.jpg scan_box=594,1573,733,1642 size=700x347
2026-12-02 12:17:25 UTC  CROP  P12 P12_c01.jpg scan_box=902,1663,1209,1789 size=700x287
2026-12-02 12:17:25 UTC  CROP  P13 P13_c01.jpg scan_box=1480,1673,1612,1789 size=700x615
2026-12-02 12:17:26 UTC  CROP  P14 P14_c01.jpg scan_box=256,2056,549,2162 size=700x253
2026-12-02 12:17:26 UTC  CROP  P15 P15_c01.jpg scan_box=1164,2027,1411,2159 size=700x374
2026-12-02 12:17:26 UTC  CROP  P16 P16_c01.jpg scan_box=227,2185,348,2301 size=700x671
2026-12-02 12:17:26 UTC  CROP  P17 P17_c01.jpg scan_box=408,2143,601,2255 size=700x406
2026-12-02 12:17:26 UTC  CROP  P18 P18_c01.jpg scan_box=660,2162,906,2243 size=700x230
2026-12-02 12:17:26 UTC  CROP  P19 P19_c01.jpg scan_box=953,2176,1075,2245 size=700x396
2026-12-02 12:18:36 UTC  READINGS  places=16 letters=30 seen_sha256=6884bc0ca4e00c41efba83998f8c42500947ec75c31987168bb3970b65c79011
2026-12-02 12:19:14 UTC  CROP  P12 P12_c02.jpg scan_box=654,1675,867,1764 size=700x292
2026-12-02 12:19:14 UTC  CROP  X01 X01_c01.jpg scan_box=747,1168,1053,1263 size=700x217 on=G02
2026-12-02 12:20:55 UTC  APPLY  places=16 changed=7 page_sha256=35b1e1b1b65973ef99d3563682c4f452be6ca05e8c92f940171a8bf0b47d1977 answers_sha256=8395f3588880add8ea2aa1a4d00d56b06983ee7f5339e78ebb932c2a5e74f051 unknown_commands=0
2026-12-02 12:20:55 UTC  DONE  all conditions hold
2026-12-02 12:43:28 UTC  READINGS  places=16 letters=30 seen_sha256=f5377c73a32783c2f6e88d9a20ee8365c077e24a0129230b20030a3a72f825df
2026-12-02 12:43:28 UTC  APPLY  places=16 changed=7 page_sha256=35b1e1b1b65973ef99d3563682c4f452be6ca05e8c92f940171a8bf0b47d1977 answers_sha256=8395f3588880add8ea2aa1a4d00d56b06983ee7f5339e78ebb932c2a5e74f051 unknown_commands=0
2026-12-02 12:43:28 UTC  DONE  all conditions hold
2026-12-02 12:44:48 UTC  DONE  all conditions hold
```
