# How the run worked: Q19_11_19_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_11_19_064

Page: cote 19, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:48 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-02 08:57:28 UTC  CROP  P01 P01_c01.jpg scan_box=174,72,405,277 size=700x621
2026-12-02 08:57:28 UTC  CROP  P01 P01_c02.jpg scan_box=510,80,1081,263 size=700x224
2026-12-02 08:57:28 UTC  CROP  P02 P02_c01.jpg scan_box=1238,40,1567,120 size=700x170
2026-12-02 08:57:28 UTC  CROP  P02 P02_c02.jpg scan_box=1273,128,1715,276 size=700x234
2026-12-02 08:57:28 UTC  CROP  P03 P03_c01.jpg scan_box=243,375,375,657 size=328x700
2026-12-02 08:57:29 UTC  CROP  P03 P03_c02.jpg scan_box=406,380,592,654 size=475x700
2026-12-02 08:57:29 UTC  CROP  P04 P04_c01.jpg scan_box=869,707,1017,791 size=700x397
2026-12-02 08:57:29 UTC  CROP  P05 P05_c01.jpg scan_box=1256,778,1506,878 size=700x280
2026-12-02 08:57:29 UTC  CROP  P06 P06_c01.jpg scan_box=1233,978,1625,1094 size=700x207
2026-12-02 08:57:29 UTC  CROP  P06 P06_c02.jpg scan_box=996,989,1259,1084 size=700x253
2026-12-02 08:57:29 UTC  CROP  P07 P07_c01.jpg scan_box=454,1216,754,1305 size=700x208
2026-12-02 08:57:30 UTC  CROP  P08 P08_c01.jpg scan_box=466,1293,799,1387 size=700x198
2026-12-02 08:57:30 UTC  CROP  P09 P09_c01.jpg scan_box=478,1374,823,1472 size=700x199
2026-12-02 08:57:30 UTC  CROP  P10 P10_c01.jpg scan_box=416,1435,971,1548 size=700x143
2026-12-02 08:57:30 UTC  CROP  P11 P11_c01.jpg scan_box=882,1613,1198,1696 size=700x184
2026-12-02 08:57:30 UTC  CROP  P12 P12_c01.jpg scan_box=533,1702,847,1841 size=700x310
2026-12-02 08:57:30 UTC  CROP  P12 P12_c02.jpg scan_box=1021,1693,1264,1801 size=700x311
2026-12-02 08:57:31 UTC  CROP  P13 P13_c01.jpg scan_box=1529,1875,1675,1963 size=700x422
2026-12-02 08:57:31 UTC  CROP  P13 P13_c02.jpg scan_box=1267,1946,1355,2031 size=700x676
2026-12-02 08:57:31 UTC  CROP  P14 P14_c01.jpg scan_box=615,2049,803,2142 size=700x346
2026-12-02 08:57:31 UTC  CROP  P14 P14_c02.jpg scan_box=1002,2003,1215,2094 size=700x299
2026-12-02 08:57:31 UTC  CROP  P15 P15_c01.jpg scan_box=609,2125,837,2191 size=700x203
2026-12-02 08:59:15 UTC  READINGS  places=15 letters=30 seen_sha256=ad78cd27e9f1698fb0c690257e4783fd775b87f286966800474adde3bb345142
2026-12-02 09:03:35 UTC  APPLY  places=15 changed=6 page_sha256=c18ffb59ac5fcb76c5166bf693c13bdedc7770145facc72c62f99562c2b431eb answers_sha256=b3102c8df9c00dbb4e8816fe6ee0ce40e09238ddfa117b106cd397a365333404 unknown_commands=0
2026-12-02 09:03:35 UTC  DONE  all conditions hold
2026-12-02 09:06:02 UTC  APPLY  places=15 changed=6 page_sha256=c18ffb59ac5fcb76c5166bf693c13bdedc7770145facc72c62f99562c2b431eb answers_sha256=ade5f2d27d7ece1d792a8b158a799e4f68256bf40fe82e0bccb38d152a84291c unknown_commands=0
2026-12-02 09:06:02 UTC  DONE  all conditions hold
2026-12-02 09:07:01 UTC  DONE  all conditions hold
```
