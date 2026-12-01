# How the run worked: N34_17_34_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_17_34_188

Page: cote 34, scan 188. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:00:31 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-01 18:01:25 UTC  CROP  P03 P03_c01.jpg scan_box=258,278,480,358 size=700x252
2026-12-01 18:01:25 UTC  CROP  P05 P05_c01.jpg scan_box=899,378,999,447 size=700x483
2026-12-01 18:01:26 UTC  CROP  P06 P06_c01.jpg scan_box=1308,362,1451,444 size=700x401
2026-12-01 18:01:26 UTC  CROP  P11 P11_c01.jpg scan_box=814,732,959,808 size=700x367
2026-12-01 18:01:27 UTC  CROP  P13 P13_c01.jpg scan_box=1256,698,1407,802 size=700x482
2026-12-01 18:01:27 UTC  CROP  P15 P15_c01.jpg scan_box=664,796,1175,873 size=700x105
2026-12-01 18:01:27 UTC  CROP  P15 P15_c02.jpg scan_box=1364,772,1616,843 size=700x197
2026-12-01 18:01:27 UTC  CROP  P15 P15_c03.jpg scan_box=847,820,1099,885 size=700x181
2026-12-01 18:01:28 UTC  CROP  P17 P17_c01.jpg scan_box=649,1210,936,1326 size=700x283
2026-12-01 18:01:28 UTC  CROP  P17 P17_c02.jpg scan_box=1033,1183,1419,1317 size=700x243
2026-12-01 18:01:28 UTC  CROP  P25 P25_c01.jpg scan_box=556,1651,730,1816 size=700x664
2026-12-01 18:01:28 UTC  CROP  P25 P25_c02.jpg scan_box=818,1630,1110,1747 size=700x280
2026-12-01 18:01:29 UTC  CROP  P25 P25_c03.jpg scan_box=1249,1587,1378,1706 size=700x646
2026-12-01 18:01:29 UTC  CROP  P27 P27_c01.jpg scan_box=1437,1891,1561,1958 size=700x378
2026-12-01 18:01:29 UTC  CROP  P29 P29_c01.jpg scan_box=1294,1966,1613,2077 size=700x244
2026-12-01 18:02:46 UTC  READINGS  places=10 letters=20 seen_sha256=e7565e02de394618329a22dd23fd1f094a76ac9390f07c02537825877f911ced
2026-12-01 18:04:08 UTC  APPLY  places=10 changed=7 page_sha256=ba14bffb62ec270c417ac389795eb16a2396c65f186fa247512ea33bdef9c0f1 answers_sha256=45b317c21489f0a7e5256d84f829c8d1db9e40927459a3885c13f46fbf16fe25 unknown_commands=0
2026-12-01 18:04:08 UTC  DONE  all conditions hold
2026-12-01 18:09:49 UTC  DONE  all conditions hold
```
