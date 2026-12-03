# How the run worked: Q157x3_62_157-3_310

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_62_157-3_310

Page: cote 157-3, scan 310. Written by tools/done.py from out/progress.log, 2026-12-03 16:26:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 11 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:15:27 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-03 16:17:06 UTC  CROP  P02 P02_c01.jpg scan_box=1098,90,1228,147 size=700x307
2026-12-03 16:17:07 UTC  CROP  P03 P03_c01.jpg scan_box=1002,142,1340,230 size=700x182
2026-12-03 16:17:07 UTC  CROP  P05 P05_c01.jpg scan_box=727,236,832,303 size=700x447
2026-12-03 16:17:07 UTC  CROP  P06 P06_c01.jpg scan_box=888,226,1067,293 size=700x262
2026-12-03 16:17:07 UTC  CROP  P09 P09_c01.jpg scan_box=684,407,797,496 size=700x551
2026-12-03 16:17:07 UTC  CROP  P09 P09_c02.jpg scan_box=781,422,926,513 size=700x439
2026-12-03 16:17:08 UTC  CROP  P12 P12_c01.jpg scan_box=273,1048,454,1153 size=700x406
2026-12-03 16:17:08 UTC  CROP  P13 P13_c01.jpg scan_box=812,1380,1047,1448 size=700x203
2026-12-03 16:17:08 UTC  CROP  P13 P13_c02.jpg scan_box=1016,1353,1234,1455 size=700x328
2026-12-03 16:17:08 UTC  CROP  P14 P14_c01.jpg scan_box=973,1555,1238,1653 size=700x259
2026-12-03 16:17:08 UTC  CROP  P15 P15_c01.jpg scan_box=380,1810,562,1875 size=700x250
2026-12-03 16:17:08 UTC  CROP  P16 P16_c01.jpg scan_box=882,1945,1166,2124 size=700x441
2026-12-03 16:17:09 UTC  CROP  P19 P19_c01.jpg scan_box=1260,2150,1666,2256 size=700x183 on=G04
2026-12-03 16:17:09 UTC  CROP  P19 P19_c02.jpg scan_box=1270,2238,1668,2311 size=700x128 on=G04
2026-12-03 16:19:47 UTC  CROP  P19 P19_c03.jpg scan_box=1330,2201,1411,2264 size=700x544 on=G04
2026-12-03 16:19:47 UTC  CROP  P19 P19_c04.jpg scan_box=1560,2231,1649,2300 size=700x543 on=G04
2026-12-03 16:21:10 UTC  READINGS  places=11 letters=11 seen_sha256=aa1b36741f5ec883aae59d196da7eb001fb18793974a182eb78bd45631b23b25
2026-12-03 16:26:05 UTC  APPLY  places=11 changed=11 page_sha256=2fbeccba746ba65de49018a7dc43fd48681344cbd28acd83052811a5e7fd4a36 answers_sha256=21ec3605abdcb4facafe4f27335efde606c1159c3995544e16f3028ff6d552c6 unknown_commands=0
2026-12-03 16:26:06 UTC  DONE  all conditions hold
```
