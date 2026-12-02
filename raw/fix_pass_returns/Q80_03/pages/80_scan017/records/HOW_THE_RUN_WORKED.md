# How the run worked: Q80_03_80_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_03_80_017

Page: cote 80, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:02 UTC  PLACES  places=23 pictures=8 his=0 placed_by_map=31
2026-12-02 11:43:27 UTC  CROP  P07 P07_c01.jpg scan_box=337,330,605,408 size=700x204
2026-12-02 11:43:27 UTC  CROP  P08 P08_c01.jpg scan_box=774,326,920,406 size=700x384
2026-12-02 11:43:27 UTC  CROP  P10 P10_c01.jpg scan_box=260,388,787,456 size=700x90
2026-12-02 11:43:28 UTC  CROP  P11 P11_c01.jpg scan_box=1515,448,1637,509 size=700x350
2026-12-02 11:43:28 UTC  CROP  P12 P12_c01.jpg scan_box=836,508,888,588 size=455x700
2026-12-02 11:43:28 UTC  CROP  P13 P13_c01.jpg scan_box=901,509,960,589 size=516x700
2026-12-02 11:43:28 UTC  CROP  P15 P15_c01.jpg scan_box=1245,592,1537,691 size=700x237
2026-12-02 11:43:28 UTC  CROP  P16 P16_c01.jpg scan_box=292,720,561,779 size=700x154
2026-12-02 11:43:29 UTC  CROP  P17 P17_c01.jpg scan_box=492,773,909,931 size=700x265
2026-12-02 11:43:29 UTC  CROP  P18 P18_c01.jpg scan_box=490,906,687,1027 size=700x430
2026-12-02 11:43:29 UTC  CROP  P21 P21_c01.jpg scan_box=234,1441,393,1525 size=700x370
2026-12-02 11:43:29 UTC  CROP  P23 P23_c01.jpg scan_box=182,1485,620,1603 size=700x189
2026-12-02 11:43:29 UTC  CROP  P24 P24_c01.jpg scan_box=756,1495,984,1579 size=700x258
2026-12-02 11:43:30 UTC  CROP  P25 P25_c01.jpg scan_box=1466,1489,1596,1577 size=700x474
2026-12-02 11:43:30 UTC  CROP  P26 P26_c01.jpg scan_box=536,1570,1114,1667 size=700x117
2026-12-02 11:43:30 UTC  CROP  P27 P27_c01.jpg scan_box=571,1678,1100,1772 size=700x124
2026-12-02 11:43:30 UTC  CROP  P28 P28_c01.jpg scan_box=917,1815,998,1893 size=700x674
2026-12-02 11:43:30 UTC  CROP  P30 P30_c01.jpg scan_box=642,1967,802,2059 size=700x402
2026-12-02 11:43:31 UTC  CROP  P31 P31_c01.jpg scan_box=1022,1970,1225,2034 size=700x221
2026-12-02 11:43:31 UTC  CROP  P33 P33_c01.jpg scan_box=1256,2173,1410,2270 size=700x441
2026-12-02 11:43:31 UTC  CROP  P34 P34_c01.jpg scan_box=11,11,491,503 size=683x700 on=page.jpg
2026-12-02 11:43:31 UTC  CROP  P35 P35_c01.jpg scan_box=11,961,399,1293 size=700x599 on=page.jpg
2026-12-02 11:43:32 UTC  CROP  P36 P36_c01.jpg scan_box=11,1405,527,2175 size=469x700 on=page.jpg
2026-12-02 11:44:01 UTC  CROP  P36 P36_c02.jpg scan_box=11,1417,503,1876 size=700x653 on=page.jpg
2026-12-02 11:44:01 UTC  CROP  P36 P36_c03.jpg scan_box=11,1796,379,2155 size=700x683 on=page.jpg
2026-12-02 11:44:02 UTC  CROP  P33 P33_c02.jpg scan_box=1423,2199,1665,2285 size=700x249 on=G06
2026-12-02 11:45:47 UTC  READINGS  places=23 letters=45 seen_sha256=23cc7f75d10a6355d72710f99017a0f4993b3d06310221dfcadd8e7fd12b236a
2026-12-02 11:49:22 UTC  CROP  X01 X01_c01.jpg scan_box=629,1090,699,1185 size=516x700 on=G04
2026-12-02 11:51:46 UTC  APPLY  places=23 changed=11 page_sha256=dabc8194f328989ec3fe11b161e6513a19904d860927cb5f52aad5d9031062f7 answers_sha256=994788c197094bdeb7aacd81bcd547e0437c07065f859ce0ae48f2a66e24c181 unknown_commands=0
2026-12-02 11:51:46 UTC  DONE  all conditions hold
2026-12-02 12:10:53 UTC  DONE  all conditions hold
```
