# How the run worked: Q147sm_11_149_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q147sm_11_149_131

Page: cote 149, scan 131. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:57 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=16
2026-12-02 16:00:36 UTC  CROP  P02 P02_c01.jpg scan_box=762,445,1024,530 size=700x227
2026-12-02 16:00:36 UTC  CROP  P03 P03_c01.jpg scan_box=392,588,796,685 size=700x168
2026-12-02 16:00:36 UTC  CROP  P04 P04_c01.jpg scan_box=300,672,644,807 size=700x275
2026-12-02 16:00:36 UTC  CROP  P05 P05_c01.jpg scan_box=309,799,443,931 size=700x690
2026-12-02 16:00:37 UTC  CROP  P06 P06_c01.jpg scan_box=579,782,756,922 size=700x554
2026-12-02 16:00:37 UTC  CROP  P07 P07_c01.jpg scan_box=784,847,1286,952 size=700x146
2026-12-02 16:00:37 UTC  CROP  P08 P08_c01.jpg scan_box=1529,854,1638,952 size=700x629
2026-12-02 16:00:37 UTC  CROP  P09 P09_c01.jpg scan_box=985,1009,1106,1095 size=700x498
2026-12-02 16:00:37 UTC  CROP  P10 P10_c01.jpg scan_box=304,1134,661,1273 size=700x273
2026-12-02 16:00:37 UTC  CROP  P11 P11_c01.jpg scan_box=772,1105,945,1228 size=700x498
2026-12-02 16:00:38 UTC  CROP  P12 P12_c01.jpg scan_box=1210,1701,1469,1798 size=700x262
2026-12-02 16:01:47 UTC  READINGS  places=12 letters=22 seen_sha256=2f2f69f4af46426d3957e8697cbaf042b0d1fca0b7578d7aa9a721606113699b
2026-12-02 16:02:43 UTC  CROP  X01 X01_c01.jpg scan_box=1265,1506,1661,1662 size=700x276 on=page.jpg
2026-12-02 16:02:43 UTC  CROP  X02 X02_c01.jpg scan_box=1181,780,1458,857 size=700x195 on=G02
2026-12-02 16:03:07 UTC  CROP  X01 X01_c02.jpg scan_box=1241,1423,1665,1555 size=700x218 on=page.jpg
2026-12-02 16:03:56 UTC  APPLY  places=12 changed=4 page_sha256=66a1685c152baf30a0748ab2a7a3f7ec136cbed6e90a9ad929c62477c966c6ac answers_sha256=355bccedfa355a6ad24efe3d05a8e986209770088ae43bd6101435400ca40a09 unknown_commands=0
2026-12-02 16:03:57 UTC  DONE  all conditions hold
```
