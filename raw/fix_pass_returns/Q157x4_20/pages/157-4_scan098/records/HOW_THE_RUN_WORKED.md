# How the run worked: Q157x4_20_157-4_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_20_157-4_098

Page: cote 157-4, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:07 UTC.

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
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:49 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-03 15:50:46 UTC  CROP  P01 P01_c01.jpg scan_box=590,147,893,274 size=700x293
2026-12-03 15:50:47 UTC  CROP  P02 P02_c01.jpg scan_box=531,435,824,579 size=700x344
2026-12-03 15:50:48 UTC  CROP  P02 P02_c02.jpg scan_box=881,450,1097,563 size=700x366
2026-12-03 15:50:49 UTC  CROP  P03 P03_c01.jpg scan_box=897,611,1212,759 size=700x329
2026-12-03 15:50:50 UTC  CROP  P04 P04_c01.jpg scan_box=1172,772,1329,851 size=700x352
2026-12-03 15:50:51 UTC  CROP  P08 P08_c01.jpg scan_box=856,1343,1208,1433 size=700x179
2026-12-03 15:50:52 UTC  CROP  P09 P09_c01.jpg scan_box=537,1835,983,2102 size=700x419
2026-12-03 15:50:53 UTC  CROP  P09 P09_c02.jpg scan_box=1181,1809,1519,1920 size=700x230
2026-12-03 15:50:54 UTC  CROP  P10 P10_c01.jpg scan_box=275,2124,496,2224 size=700x317
2026-12-03 15:50:55 UTC  CROP  P11 P11_c01.jpg scan_box=1289,2065,1448,2141 size=700x335
2026-12-03 15:50:56 UTC  CROP  P13 P13_c01.jpg scan_box=947,2179,1192,2256 size=700x220
2026-12-03 15:50:57 UTC  CROP  P14 P14_c01.jpg scan_box=1159,2089,1582,2200 size=700x184
2026-12-03 15:50:58 UTC  CROP  P16 P16_c01.jpg scan_box=1399,2144,1660,2251 size=700x287
2026-12-03 15:51:48 UTC  CROP  P14 P14_c02.jpg scan_box=1029,2233,1537,2341 size=700x149
2026-12-03 15:51:49 UTC  CROP  P12 P12_c01.jpg scan_box=287,2201,572,2323 size=700x300
2026-12-03 15:51:50 UTC  CROP  P09 P09_c03.jpg scan_box=957,1937,1156,2102 size=700x580
2026-12-03 15:52:14 UTC  READINGS  places=11 letters=11 seen_sha256=6be023ac42192b753b8dec129bd1986fb7c198c8cb0e4bc3273ad9b2be49b4d1
2026-12-03 15:54:06 UTC  APPLY  places=11 changed=8 page_sha256=15a6726e68abfe810ef7e4e4d829280d9317f47d019be974ee90d0fc2e3154a8 answers_sha256=76d286468f00a448557f7dce8ac295779be72bbce4e35a72a4673b4b890e285b unknown_commands=0
2026-12-03 15:54:07 UTC  DONE  all conditions hold
```
