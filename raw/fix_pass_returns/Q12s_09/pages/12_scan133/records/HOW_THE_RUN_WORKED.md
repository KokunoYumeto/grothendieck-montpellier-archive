# How the run worked: Q12s_09_12_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_09_12_133

Page: cote 12, scan 133. Written by tools/done.py from out/progress.log, 2026-12-02 16:38:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:01:46 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-02 16:03:12 UTC  CROP  P01 P01_c01.jpg scan_box=423,51,550,130 size=700x435 on=G01
2026-12-02 16:03:12 UTC  CROP  P02 P02_c01.jpg scan_box=884,302,1162,363 size=700x154 on=G01
2026-12-02 16:03:13 UTC  CROP  P03 P03_c01.jpg scan_box=966,747,1226,817 size=700x188 on=G02
2026-12-02 16:03:13 UTC  CROP  P04 P04_c01.jpg scan_box=1016,794,1112,859 size=700x474 on=G02
2026-12-02 16:03:13 UTC  CROP  P05 P05_c01.jpg scan_box=1117,790,1199,862 size=700x615 on=G02
2026-12-02 16:03:13 UTC  CROP  P06 P06_c01.jpg scan_box=282,886,387,991 size=700x700 on=G02
2026-12-02 16:03:13 UTC  CROP  P08 P08_c01.jpg scan_box=1458,866,1657,959 size=700x327 on=G02
2026-12-02 16:03:13 UTC  CROP  P09 P09_c01.jpg scan_box=256,1038,389,1102 size=700x337 on=G02
2026-12-02 16:03:13 UTC  CROP  P11 P11_c01.jpg scan_box=740,1065,1317,1180 size=700x140 on=G03
2026-12-02 16:03:14 UTC  CROP  P11 P11_c02.jpg scan_box=1206,1181,1661,1284 size=700x158 on=G03
2026-12-02 16:03:14 UTC  CROP  P12 P12_c01.jpg scan_box=1081,1348,1409,1424 size=700x162 on=G03
2026-12-02 16:03:14 UTC  CROP  P13 P13_c01.jpg scan_box=710,1602,988,1760 size=700x398 on=G04
2026-12-02 16:04:32 UTC  CROP  P08 P08_c02.jpg scan_box=1566,865,1647,950 size=667x700 on=G02
2026-12-02 16:04:32 UTC  CROP  X01 X01_c01.jpg scan_box=942,676,1151,745 size=700x231 on=G02
2026-12-02 16:24:54 UTC  READINGS  places=11 letters=11 seen_sha256=8e82fe9b07f0fc82023d36684721c288bc5d3a4f51cd3dc1efc68efe8045a8ca
2026-12-02 16:26:55 UTC  APPLY  places=11 changed=7 page_sha256=1d7ccb64417382466c596fdb96ceedd59df7430b2a42f1d4b0af3c1eb1cfea7e answers_sha256=fd344e3c55ae072224918dca4e662f14e1a1929aa896ff32e1cd47ec216226c0 unknown_commands=0
2026-12-02 16:26:55 UTC  DONE  all conditions hold
2026-12-02 16:38:45 UTC  DONE  all conditions hold
```
