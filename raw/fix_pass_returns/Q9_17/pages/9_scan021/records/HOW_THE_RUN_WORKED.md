# How the run worked: Q9_17_9_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_17_9_021

Page: cote 9, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:23 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=22
2026-12-02 12:31:59 UTC  CROP  P01 P01_c01.jpg scan_box=950,91,1161,141 size=700x166
2026-12-02 12:31:59 UTC  CROP  P02 P02_c01.jpg scan_box=415,187,742,294 size=700x229
2026-12-02 12:31:59 UTC  CROP  P02 P02_c02.jpg scan_box=753,188,950,282 size=700x334
2026-12-02 12:31:59 UTC  CROP  P03 P03_c01.jpg scan_box=903,136,1386,212 size=700x110
2026-12-02 12:32:00 UTC  CROP  P03 P03_c02.jpg scan_box=1375,124,1772,222 size=700x173
2026-12-02 12:32:00 UTC  CROP  P04 P04_c01.jpg scan_box=672,339,864,408 size=700x252
2026-12-02 12:32:00 UTC  CROP  P05 P05_c01.jpg scan_box=275,443,406,502 size=700x315
2026-12-02 12:32:00 UTC  CROP  P06 P06_c01.jpg scan_box=263,508,596,622 size=700x240
2026-12-02 12:32:01 UTC  CROP  P08 P08_c01.jpg scan_box=1312,453,1687,578 size=700x233
2026-12-02 12:32:01 UTC  CROP  P10 P10_c01.jpg scan_box=773,826,864,916 size=700x692
2026-12-02 12:32:01 UTC  CROP  P11 P11_c01.jpg scan_box=776,827,1005,915 size=700x269
2026-12-02 12:32:01 UTC  CROP  P13 P13_c01.jpg scan_box=1369,924,1458,988 size=700x503
2026-12-02 12:32:01 UTC  CROP  P14 P14_c01.jpg scan_box=1431,1119,1553,1226 size=700x614
2026-12-02 12:32:02 UTC  CROP  P15 P15_c01.jpg scan_box=1400,1308,1777,1500 size=700x356
2026-12-02 12:32:02 UTC  CROP  P16 P16_c01.jpg scan_box=771,1580,1150,1688 size=700x199
2026-12-02 12:32:02 UTC  CROP  P17 P17_c01.jpg scan_box=280,1726,585,1823 size=700x223
2026-12-02 12:32:02 UTC  CROP  P19 P19_c01.jpg scan_box=279,1842,435,1903 size=700x274
2026-12-02 12:32:02 UTC  CROP  P20 P20_c01.jpg scan_box=586,1856,964,1963 size=700x198
2026-12-02 12:32:02 UTC  CROP  P21 P21_c01.jpg scan_box=689,2042,1037,2139 size=700x195
2026-12-02 12:32:03 UTC  CROP  P22 P22_c01.jpg scan_box=892,2128,1260,2248 size=700x228
2026-12-02 12:32:03 UTC  CROP  P22 P22_c02.jpg scan_box=602,2133,1045,2253 size=700x190
2026-12-02 12:33:40 UTC  READINGS  places=18 letters=36 seen_sha256=5d8255fcd9660a943aa1b8692248b4742558a4c8d3b591d371a39c308cb514e2
2026-12-02 12:35:18 UTC  CROP  P08 P08_c02.jpg scan_box=1348,484,1467,554 size=700x412
2026-12-02 12:36:50 UTC  CROP  P22 P22_c03.jpg scan_box=1120,2106,1331,2232 size=700x418 on=page.jpg
2026-12-02 12:38:13 UTC  APPLY  places=18 changed=5 page_sha256=a23dbdbde6355a286c59c6f3b83659abbbf0dd7c264cf45b170224c5926c633d answers_sha256=12c6c9b00c1a9fe6b2109f063fa8577abad33736b0e3b9ec92882c1897360daa unknown_commands=0
2026-12-02 12:38:14 UTC  DONE  all conditions hold
2026-12-02 13:08:34 UTC  DONE  all conditions hold
```
