# How the run worked: FIXS15_34_126

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS15_34_126

Page: cote 34, scan 126. Written by tools/done.py from out/progress.log, 2026-12-01 15:20:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:08:17 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=10
2026-12-01 15:08:57 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=10
2026-12-01 15:09:19 UTC  CROP  P01 P01_c01.jpg scan_box=239,61,784,145 size=700x108
2026-12-01 15:09:19 UTC  CROP  P01 P01_c02.jpg scan_box=788,70,1263,148 size=700x115
2026-12-01 15:09:19 UTC  CROP  P02 P02_c01.jpg scan_box=1174,175,1352,259 size=700x330
2026-12-01 15:09:19 UTC  CROP  P06 P06_c01.jpg scan_box=1246,370,1405,446 size=700x335
2026-12-01 15:09:19 UTC  CROP  P11 P11_c01.jpg scan_box=936,657,1219,719 size=700x153
2026-12-01 15:09:19 UTC  CROP  P13 P13_c01.jpg scan_box=492,1067,915,1137 size=700x116
2026-12-01 15:09:19 UTC  CROP  P14 P14_c01.jpg scan_box=877,1138,997,1225 size=700x508
2026-12-01 15:09:19 UTC  CROP  P15 P15_c01.jpg scan_box=1244,1124,1362,1206 size=700x486
2026-12-01 15:09:19 UTC  CROP  P19 P19_c01.jpg scan_box=686,1361,808,1431 size=700x402
2026-12-01 15:09:19 UTC  CROP  P20 P20_c01.jpg scan_box=851,1363,963,1425 size=700x388
2026-12-01 15:09:19 UTC  CROP  P25 P25_c01.jpg scan_box=970,1797,1323,1899 size=700x202
2026-12-01 15:09:19 UTC  CROP  P25 P25_c02.jpg scan_box=1294,1794,1612,1886 size=700x203
2026-12-01 15:09:51 UTC  READINGS  places=10 letters=14 seen_sha256=c0d484b095e97ba9934ebbcd7e6427985b9db0f1d194a6b16b66be4ef44c97e5
2026-12-01 15:10:02 UTC  CROP  P02 P02_c02.jpg scan_box=1194,167,1415,228 size=700x193
2026-12-01 15:10:02 UTC  CROP  P25 P25_c03.jpg scan_box=280,1842,392,1915 size=700x456
2026-12-01 15:10:22 UTC  CROP  P25 P25_c04.jpg scan_box=159,1848,255,1924 size=700x554 on=page.jpg
2026-12-01 15:10:28 UTC  CROP  P25 P25_c05.jpg scan_box=194,1836,354,1924 size=700x385 on=page.jpg
2026-12-01 15:10:54 UTC  APPLY  places=10 changed=5 page_sha256=a0dafdaa07755fe806365d97052d932f29f99213b21a6f467de21d345c78bd2b answers_sha256=1bce88ac4fe5efdec748043358e2721c0f100eb13098aefe109d0610e13a6bae unknown_commands=0
2026-12-01 15:10:55 UTC  DONE  all conditions hold
2026-12-01 15:20:39 UTC  DONE  all conditions hold
```
