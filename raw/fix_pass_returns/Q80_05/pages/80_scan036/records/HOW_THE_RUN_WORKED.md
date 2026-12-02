# How the run worked: Q80_05_80_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_05_80_036

Page: cote 80, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:19:42 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=12
2026-12-02 13:20:52 UTC  CROP  P01 P01_c01.jpg scan_box=275,72,580,149 size=700x177
2026-12-02 13:20:53 UTC  CROP  P06 P06_c01.jpg scan_box=914,662,1362,812 size=700x234
2026-12-02 13:20:53 UTC  CROP  P06 P06_c02.jpg scan_box=1035,808,1464,952 size=700x235
2026-12-02 13:20:54 UTC  CROP  P07 P07_c01.jpg scan_box=384,1003,662,1091 size=700x222
2026-12-02 13:20:54 UTC  CROP  P08 P08_c01.jpg scan_box=847,971,1020,1061 size=700x364
2026-12-02 13:20:54 UTC  CROP  P09 P09_c01.jpg scan_box=230,1126,540,1394 size=700x605
2026-12-02 13:20:55 UTC  CROP  P09 P09_c02.jpg scan_box=538,1382,973,1667 size=700x459
2026-12-02 13:20:55 UTC  CROP  P10 P10_c01.jpg scan_box=1540,1768,1627,1874 size=575x700
2026-12-02 13:20:56 UTC  CROP  P12 P12_c01.jpg scan_box=547,2153,781,2273 size=700x359
2026-12-02 13:20:56 UTC  CROP  P13 P13_c01.jpg scan_box=8,598,403,1073 size=582x700 on=G03
2026-12-02 13:22:33 UTC  CROP  P13 P13_c02.jpg scan_box=23,588,232,780 size=700x643 on=G03
2026-12-02 13:22:34 UTC  CROP  P09 P09_c03.jpg scan_box=1009,1250,1528,1411 size=700x217
2026-12-02 13:23:40 UTC  READINGS  places=8 letters=16 seen_sha256=b192d8454688173fd527d24e7cddda3bb618b0ac2ffe7cb888d82092d2b3108c
2026-12-02 13:28:05 UTC  APPLY  places=8 changed=3 page_sha256=1bf9b5321707c065f0013f0c5ecc153ccfa53cd6ed229a94969b06ab75049bbe answers_sha256=f1b891013e54ea205f222f5db147aa867d81d88114570cea7299b200c6020b76 unknown_commands=0
2026-12-02 13:28:05 UTC  DONE  all conditions hold
2026-12-02 13:29:20 UTC  DONE  all conditions hold
```
