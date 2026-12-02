# How the run worked: Q83_06_83_207

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_06_83_207

Page: cote 83, scan 207. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:19 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=6
2026-12-02 12:37:09 UTC  CROP  P01 P01_c01.jpg scan_box=29,63,156,184 size=700x667
2026-12-02 12:37:09 UTC  CROP  P02 P02_c01.jpg scan_box=233,54,416,254 size=640x700
2026-12-02 12:37:10 UTC  CROP  P03 P03_c01.jpg scan_box=890,300,1175,371 size=700x174
2026-12-02 12:37:10 UTC  CROP  P03 P03_c02.jpg scan_box=948,124,1320,221 size=700x183
2026-12-02 12:37:10 UTC  CROP  P04 P04_c01.jpg scan_box=954,374,1157,551 size=700x610
2026-12-02 12:37:10 UTC  CROP  P06 P06_c01.jpg scan_box=1348,520,1552,654 size=700x460
2026-12-02 12:37:11 UTC  CROP  P07 P07_c01.jpg scan_box=1028,644,1270,712 size=700x197
2026-12-02 12:37:11 UTC  CROP  P07 P07_c02.jpg scan_box=1281,721,1715,891 size=700x274
2026-12-02 12:37:11 UTC  CROP  P08 P08_c01.jpg scan_box=423,1333,811,1547 size=700x386
2026-12-02 12:37:11 UTC  CROP  X01 X01_c01.jpg scan_box=814,578,1115,648 size=700x163 on=G01
2026-12-02 12:38:15 UTC  READINGS  places=7 letters=14 seen_sha256=1c01ab8cafad51a1a300cd6a1e2204368d21ddce082cf74cbd9e128e96cfed12
2026-12-02 12:38:53 UTC  CROP  P04 P04_c02.jpg scan_box=2071,254,2268,476 size=621x700
2026-12-02 12:38:53 UTC  CROP  P07 P07_c03.jpg scan_box=1660,644,1916,726 size=700x224
2026-12-02 12:40:08 UTC  APPLY  places=7 changed=6 page_sha256=0702eeed229acec370b96da5650ecf61d61263d12d202e00f14f58bacd2633ec answers_sha256=6f1c4a4a2e18798fdc8c3239c55e6e198f73ad78f0771e4dd9ae013e3d708692 unknown_commands=0
2026-12-02 12:40:08 UTC  DONE  all conditions hold
2026-12-02 12:55:26 UTC  DONE  all conditions hold
```
