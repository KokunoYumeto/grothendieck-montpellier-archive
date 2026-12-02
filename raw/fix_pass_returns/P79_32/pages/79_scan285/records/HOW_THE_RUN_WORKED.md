# How the run worked: P79_32_79_285

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_32_79_285

Page: cote 79, scan 285. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:15:24 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=9
2026-12-02 08:17:11 UTC  CROP  P01 P01_c01.jpg scan_box=312,22,715,254 size=700x403
2026-12-02 08:17:11 UTC  CROP  P01 P01_c02.jpg scan_box=1183,24,1441,163 size=700x377
2026-12-02 08:17:11 UTC  CROP  P02 P02_c01.jpg scan_box=783,469,870,542 size=700x587
2026-12-02 08:17:11 UTC  CROP  P03 P03_c01.jpg scan_box=847,315,1130,545 size=700x569
2026-12-02 08:17:11 UTC  CROP  P03 P03_c02.jpg scan_box=1129,303,1413,526 size=700x550
2026-12-02 08:17:11 UTC  CROP  P04 P04_c01.jpg scan_box=385,854,491,947 size=700x614
2026-12-02 08:17:12 UTC  CROP  P05 P05_c01.jpg scan_box=324,633,445,704 size=700x411
2026-12-02 08:17:12 UTC  CROP  P06 P06_c01.jpg scan_box=519,723,702,816 size=700x356
2026-12-02 08:17:12 UTC  CROP  P07 P07_c01.jpg scan_box=933,491,1153,669 size=700x566
2026-12-02 08:17:12 UTC  CROP  P08 P08_c01.jpg scan_box=923,679,1256,800 size=700x254
2026-12-02 08:17:12 UTC  CROP  P09 P09_c01.jpg scan_box=1205,367,1661,990 size=512x700 on=page.jpg
2026-12-02 08:17:13 UTC  CROP  P10 P10_c01.jpg scan_box=782,903,1080,1049 size=700x343
2026-12-02 08:17:13 UTC  CROP  P11 P11_c01.jpg scan_box=369,945,731,1221 size=700x534
2026-12-02 08:17:13 UTC  CROP  P11 P11_c02.jpg scan_box=857,1043,1417,1172 size=700x161
2026-12-02 08:17:13 UTC  CROP  P12 P12_c01.jpg scan_box=19,1033,216,1529 size=278x700 on=page.jpg
2026-12-02 08:17:13 UTC  CROP  P13 P13_c01.jpg scan_box=736,1340,855,1433 size=700x547
2026-12-02 08:17:13 UTC  CROP  P13 P13_c02.jpg scan_box=877,1439,1166,1539 size=700x242
2026-12-02 08:17:14 UTC  CROP  P15 P15_c01.jpg scan_box=810,1551,1416,1857 size=700x353
2026-12-02 08:17:14 UTC  CROP  P16 P16_c01.jpg scan_box=76,1597,598,1856 size=700x347
2026-12-02 08:17:14 UTC  CROP  P16 P16_c02.jpg scan_box=64,1787,532,2054 size=700x399
2026-12-02 08:17:14 UTC  CROP  P16 P16_c03.jpg scan_box=933,1849,1629,2059 size=700x211
2026-12-02 08:17:14 UTC  CROP  P17 P17_c01.jpg scan_box=265,2121,639,2351 size=700x430
2026-12-02 08:17:14 UTC  CROP  P17 P17_c02.jpg scan_box=862,2089,1187,2330 size=700x519
2026-12-02 08:24:45 UTC  READINGS  places=16 letters=32 seen_sha256=5aca564d8a10f751293ccbdffc81045b07f6daa91fcc316a95f07c063ea8baf2
2026-12-02 08:26:55 UTC  CROP  P16 P16_c04.jpg scan_box=169,1621,298,1714 size=700x505
2026-12-02 08:29:23 UTC  APPLY  places=16 changed=7 page_sha256=99d011ced1d8b2afe6d2e5198ee650387788d36ac9f62ed5787cc80d56cb8eb2 answers_sha256=0c6d8ea81d264ace3017813056458c2e9bc0a71467be297a57d7f2b7f16920ee unknown_commands=0
2026-12-02 08:29:23 UTC  DONE  all conditions hold
2026-12-02 08:31:08 UTC  APPLY  places=16 changed=7 page_sha256=99d011ced1d8b2afe6d2e5198ee650387788d36ac9f62ed5787cc80d56cb8eb2 answers_sha256=f18ad78dc7e221706b9abb652fffb5d660221c2ac4886e9fd6aad2b6a2004026 unknown_commands=0
2026-12-02 08:31:08 UTC  DONE  all conditions hold
2026-12-02 08:31:37 UTC  DONE  all conditions hold
```
