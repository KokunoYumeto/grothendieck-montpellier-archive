# How the run worked: Q53s_01_53_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q53s_01_53_010

Page: cote 53, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 16:04:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 9 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:09 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=36
2026-12-02 15:57:43 UTC  CROP  P03 P03_c01.jpg scan_box=1445,313,1558,362 size=700x304
2026-12-02 15:57:44 UTC  CROP  P04 P04_c01.jpg scan_box=1105,412,1217,475 size=700x394
2026-12-02 15:57:44 UTC  CROP  P06 P06_c01.jpg scan_box=702,533,770,575 size=700x432
2026-12-02 15:57:44 UTC  CROP  P07 P07_c01.jpg scan_box=884,523,1191,578 size=700x125
2026-12-02 15:57:44 UTC  CROP  P15 P15_c01.jpg scan_box=933,623,1147,668 size=700x147
2026-12-02 15:57:44 UTC  CROP  P17 P17_c01.jpg scan_box=1286,667,1442,724 size=700x256
2026-12-02 15:57:44 UTC  CROP  P19 P19_c01.jpg scan_box=330,778,454,832 size=700x305
2026-12-02 15:57:45 UTC  CROP  P21 P21_c01.jpg scan_box=734,779,973,840 size=700x179
2026-12-02 15:57:45 UTC  CROP  X01 X01_c01.jpg scan_box=1299,903,1386,953 size=700x402 on=G03
2026-12-02 15:57:45 UTC  CROP  X01 X01_c02.jpg scan_box=1376,909,1451,970 size=700x569 on=G03
2026-12-02 15:57:45 UTC  CROP  P26 P26_c01.jpg scan_box=1340,1287,1612,1348 size=700x157
2026-12-02 15:57:45 UTC  CROP  P27 P27_c01.jpg scan_box=315,1734,657,1809 size=700x154
2026-12-02 15:57:45 UTC  CROP  P29 P29_c01.jpg scan_box=1301,2020,1644,2077 size=700x116
2026-12-02 15:57:46 UTC  CROP  P32 P32_c01.jpg scan_box=1459,2068,1570,2136 size=700x429
2026-12-02 15:57:46 UTC  CROP  P33 P33_c01.jpg scan_box=287,2161,402,2210 size=700x298
2026-12-02 15:57:46 UTC  CROP  P34 P34_c01.jpg scan_box=1063,2109,1230,2181 size=700x302
2026-12-02 15:57:46 UTC  CROP  P35 P35_c01.jpg scan_box=710,2186,973,2218 size=700x85
2026-12-02 15:57:46 UTC  CROP  P36 P36_c01.jpg scan_box=934,2172,1009,2219 size=700x439
2026-12-02 15:59:29 UTC  CROP  P37 P37_c01.jpg scan_box=32,1390,208,1482 size=700x366 on=G04
2026-12-02 16:00:37 UTC  READINGS  places=17 letters=17 seen_sha256=ddeb462ec73b768bfadf124a32cbfe85c1d839516dffd414e3f021e079552db3
2026-12-02 16:04:02 UTC  APPLY  places=17 changed=10 page_sha256=3dc346def9f6081274ab199fa2007c70948d9d3dc4c10da7341ad1ebcd915e6b answers_sha256=6a1bd5ededd86f98e651e66cb9fbe2245fcb12ce11b61bb9767e1e0321bc7cd9 unknown_commands=0
2026-12-02 16:04:02 UTC  DONE  all conditions hold
```
