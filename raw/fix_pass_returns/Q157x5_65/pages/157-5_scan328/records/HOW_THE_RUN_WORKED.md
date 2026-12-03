# How the run worked: Q157x5_65_157-5_328

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_65_157-5_328

Page: cote 157-5, scan 328. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:04 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=14
2026-12-03 15:38:23 UTC  CROP  P01 P01_c01.jpg scan_box=429,160,552,265 size=700x598
2026-12-03 15:38:23 UTC  CROP  P02 P02_c01.jpg scan_box=1165,158,1348,245 size=700x333
2026-12-03 15:38:24 UTC  CROP  P03 P03_c01.jpg scan_box=429,299,851,395 size=700x159
2026-12-03 15:38:24 UTC  CROP  P05 P05_c01.jpg scan_box=203,733,475,839 size=700x273
2026-12-03 15:38:24 UTC  CROP  P07 P07_c01.jpg scan_box=1128,829,1267,906 size=700x388
2026-12-03 15:38:25 UTC  CROP  P08 P08_c01.jpg scan_box=1252,1058,1327,1137 size=665x700
2026-12-03 15:38:25 UTC  CROP  P11 P11_c01.jpg scan_box=699,1974,811,2041 size=700x419
2026-12-03 15:38:26 UTC  CROP  P14 P14_c01.jpg scan_box=1514,2196,1613,2260 size=700x453
2026-12-03 15:38:56 UTC  READINGS  places=8 letters=8 seen_sha256=833f33fd761c54088ee306630ba04d42a070193dd8e52dfae8dfbdb2487e7786
2026-12-03 15:39:18 UTC  CROP  P02 P02_c02.jpg scan_box=914,166,1125,287 size=700x401
2026-12-03 15:39:19 UTC  CROP  X01 X01_c01.jpg scan_box=1301,1183,1508,1255 size=700x243 on=G02
2026-12-03 15:40:02 UTC  CROP  P02 P02_c03.jpg scan_box=202,1330,438,1447 size=700x347 on=G02
2026-12-03 15:40:52 UTC  APPLY  places=8 changed=8 page_sha256=b7b696afc8c460edf40e175f74d56b18cb7a77335d2fc89720459686ef48e6b4 answers_sha256=9ce3e29ad6c5ec22c21c9865cff35dcca9206f9d4fc238fb244fb12dfa5ab8fb unknown_commands=0
2026-12-03 15:40:52 UTC  DONE  all conditions hold
2026-12-03 15:46:58 UTC  DONE  all conditions hold
```
