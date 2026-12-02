# How the run worked: Q60_07_60_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_07_60_041

Page: cote 60, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:13 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-02 12:38:46 UTC  CROP  P01 P01_c01.jpg scan_box=606,32,1221,115 size=700x94
2026-12-02 12:38:46 UTC  CROP  P02 P02_c01.jpg scan_box=941,113,1289,179 size=700x133
2026-12-02 12:38:46 UTC  CROP  P04 P04_c01.jpg scan_box=368,296,683,361 size=700x144
2026-12-02 12:38:47 UTC  CROP  P05 P05_c01.jpg scan_box=849,299,960,367 size=700x429
2026-12-02 12:38:47 UTC  CROP  P06 P06_c01.jpg scan_box=714,399,1263,511 size=700x143
2026-12-02 12:38:47 UTC  CROP  P07 P07_c01.jpg scan_box=388,931,664,1026 size=700x241
2026-12-02 12:38:47 UTC  CROP  P07 P07_c02.jpg scan_box=1149,937,1362,1011 size=700x243
2026-12-02 12:38:47 UTC  CROP  P08 P08_c01.jpg scan_box=274,1147,871,1254 size=700x125
2026-12-02 12:38:48 UTC  CROP  P08 P08_c02.jpg scan_box=848,1119,1547,1226 size=700x107
2026-12-02 12:38:48 UTC  CROP  P09 P09_c01.jpg scan_box=731,1275,851,1383 size=700x630
2026-12-02 12:38:48 UTC  CROP  P10 P10_c01.jpg scan_box=889,1286,1164,1364 size=700x199
2026-12-02 12:38:48 UTC  CROP  P11 P11_c01.jpg scan_box=438,1414,547,1545 size=582x700
2026-12-02 12:38:49 UTC  CROP  P14 P14_c01.jpg scan_box=804,1660,1071,1751 size=700x239
2026-12-02 12:38:49 UTC  CROP  P16 P16_c01.jpg scan_box=617,1800,729,1885 size=700x531
2026-12-02 12:38:49 UTC  CROP  P17 P17_c01.jpg scan_box=854,1796,965,1882 size=700x542
2026-12-02 12:38:49 UTC  CROP  P18 P18_c01.jpg scan_box=582,1977,739,2062 size=700x379
2026-12-02 12:38:50 UTC  CROP  P18 P18_c02.jpg scan_box=945,1872,1070,1958 size=700x482
2026-12-02 12:38:50 UTC  CROP  X01 X01_c01.jpg scan_box=427,1678,670,1778 size=700x288 on=G05
2026-12-02 12:41:44 UTC  CROP  P08 P08_c03.jpg scan_box=265,1307,438,1414 size=700x433 on=G04
2026-12-02 12:42:19 UTC  READINGS  places=16 letters=29 seen_sha256=793fc1726bc4d3df63e3f68662208e0c462d576a3c31d7b84b5b53d51732966e
2026-12-02 12:46:49 UTC  APPLY  places=16 changed=14 page_sha256=9424a94d60598a11639cd7b80940c7748fb25804ac3de65ff7d43ee7f5d07288 answers_sha256=17368957f241b10730f5016291a5be2ce4f0f4f9c33f198e2df01c614e1628d3 unknown_commands=0
2026-12-02 12:46:50 UTC  DONE  all conditions hold
2026-12-02 12:51:00 UTC  DONE  all conditions hold
```
