# How the run worked: Q19_15_19_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_15_19_087

Page: cote 19, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:43 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=20
2026-12-02 12:46:49 UTC  CROP  P01 P01_c01.jpg scan_box=241,80,349,215 size=560x700 on=page.jpg
2026-12-02 12:46:51 UTC  CROP  P02 P02_c01.jpg scan_box=670,355,772,495 size=510x700
2026-12-02 12:46:52 UTC  CROP  P02 P02_c02.jpg scan_box=865,502,1031,592 size=700x380
2026-12-02 12:46:53 UTC  CROP  P02 P02_c03.jpg scan_box=359,520,511,638 size=700x543
2026-12-02 12:46:54 UTC  CROP  P03 P03_c01.jpg scan_box=943,693,1430,803 size=700x158
2026-12-02 12:46:54 UTC  CROP  P03 P03_c02.jpg scan_box=961,825,1229,935 size=700x287
2026-12-02 12:46:55 UTC  CROP  P03 P03_c03.jpg scan_box=965,945,1285,1142 size=700x431
2026-12-02 12:46:55 UTC  CROP  P04 P04_c01.jpg scan_box=632,1124,994,1246 size=700x236
2026-12-02 12:46:56 UTC  CROP  P05 P05_c01.jpg scan_box=1291,1116,1427,1210 size=700x484 on=G03
2026-12-02 12:46:56 UTC  CROP  P08 P08_c01.jpg scan_box=977,1348,1102,1450 size=700x571
2026-12-02 12:46:57 UTC  CROP  P11 P11_c01.jpg scan_box=948,1634,1431,1750 size=700x168
2026-12-02 12:46:57 UTC  CROP  P11 P11_c02.jpg scan_box=997,1747,1462,1988 size=700x363
2026-12-02 12:46:57 UTC  CROP  P11 P11_c03.jpg scan_box=429,1655,744,1772 size=700x260
2026-12-02 12:46:58 UTC  CROP  P14 P14_c01.jpg scan_box=811,1963,890,2048 size=651x700
2026-12-02 12:46:58 UTC  CROP  P15 P15_c01.jpg scan_box=880,1967,965,2058 size=654x700
2026-12-02 12:46:58 UTC  CROP  P16 P16_c01.jpg scan_box=289,2050,396,2132 size=700x536
2026-12-02 12:46:58 UTC  CROP  P18 P18_c01.jpg scan_box=399,2090,887,2153 size=700x90
2026-12-02 12:46:59 UTC  CROP  P19 P19_c01.jpg scan_box=1175,2035,1315,2133 size=700x490
2026-12-02 12:49:07 UTC  CROP  P07 P07_c01.jpg scan_box=1160,1260,1338,1335 size=700x295
2026-12-02 12:49:08 UTC  CROP  P20 P20_c01.jpg scan_box=1544,2038,1649,2117 size=700x527
2026-12-02 12:49:52 UTC  READINGS  places=14 letters=27 seen_sha256=c40ac2ed831311f47fdaf00dfbede0f5b3ace19a3dc7e9366f5e19324e9895a0
2026-12-02 12:53:14 UTC  APPLY  places=14 changed=8 page_sha256=bcaf81058ae4e2034b53abd9bac23be86e73f896e44f6dad1cc705fce4c3cbeb answers_sha256=77fcb96a84c57e23256b7504e755500dffc4f8eaf142a19db91270dd253afdd0 unknown_commands=0
2026-12-02 12:53:14 UTC  DONE  all conditions hold
2026-12-02 13:00:20 UTC  DONE  all conditions hold
2026-12-02 13:04:31 UTC  DONE  all conditions hold
```
