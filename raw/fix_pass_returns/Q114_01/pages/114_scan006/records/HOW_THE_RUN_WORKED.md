# How the run worked: Q114_01_114_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q114_01_114_006

Page: cote 114, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:37:57 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=17
2026-12-02 09:39:44 UTC  CROP  P02 P02_c01.jpg scan_box=741,53,1103,146 size=700x180
2026-12-02 09:39:44 UTC  CROP  P03 P03_c01.jpg scan_box=1438,83,1652,188 size=700x343
2026-12-02 09:39:44 UTC  CROP  P05 P05_c01.jpg scan_box=848,157,1460,253 size=700x110
2026-12-02 09:39:44 UTC  CROP  P06 P06_c01.jpg scan_box=508,255,1018,387 size=700x181
2026-12-02 09:39:45 UTC  CROP  P06 P06_c02.jpg scan_box=977,262,1543,408 size=700x181
2026-12-02 09:39:45 UTC  CROP  P08 P08_c01.jpg scan_box=508,611,876,704 size=700x177
2026-12-02 09:39:45 UTC  CROP  P10 P10_c01.jpg scan_box=794,706,1062,813 size=700x279
2026-12-02 09:39:45 UTC  CROP  P12 P12_c01.jpg scan_box=604,931,1241,1035 size=700x114
2026-12-02 09:39:45 UTC  CROP  P13 P13_c01.jpg scan_box=172,1063,622,1256 size=700x300
2026-12-02 09:39:46 UTC  CROP  P14 P14_c01.jpg scan_box=1372,1098,1535,1202 size=700x447
2026-12-02 09:39:46 UTC  CROP  P14 P14_c02.jpg scan_box=748,1189,854,1305 size=640x700
2026-12-02 09:39:46 UTC  CROP  P15 P15_c01.jpg scan_box=265,1339,973,1582 size=700x240
2026-12-02 09:39:46 UTC  CROP  P15 P15_c02.jpg scan_box=1234,1885,1650,2067 size=700x306
2026-12-02 09:39:46 UTC  CROP  P16 P16_c01.jpg scan_box=293,1883,648,2088 size=700x404
2026-12-02 09:39:47 UTC  CROP  P17 P17_c01.jpg scan_box=496,2225,1102,2353 size=700x148
2026-12-02 09:39:47 UTC  CROP  P17 P17_c02.jpg scan_box=1178,2291,1591,2431 size=700x237
2026-12-02 09:39:47 UTC  CROP  P18 P18_c01.jpg scan_box=161,822,222,907 size=502x700 on=G02
2026-12-02 09:41:28 UTC  READINGS  places=13 letters=25 seen_sha256=fec7f803d0e7a846802220db1909fd4315e9909059c1ebd900f5b7841d9cfe9c
2026-12-02 09:42:49 UTC  CROP  P17 P17_c03.jpg scan_box=519,2125,744,2224 size=700x308
2026-12-02 09:42:49 UTC  CROP  P15 P15_c03.jpg scan_box=460,1666,1048,1769 size=700x123
2026-12-02 09:42:49 UTC  CROP  P15 P15_c04.jpg scan_box=1240,1743,1664,1851 size=700x178
2026-12-02 09:52:18 UTC  APPLY  places=13 changed=7 page_sha256=0d18d7370805cddfdb177a49cfa29a7ee1ef717b0bf6aa327a746fb5b4e351c3 answers_sha256=8cea2bd80508ebe1f24b4745863e1201af9c87c30b9328d66314d13d1dd21de5 unknown_commands=0
2026-12-02 09:52:18 UTC  DONE  all conditions hold
2026-12-02 09:52:51 UTC  DONE  all conditions hold
```
