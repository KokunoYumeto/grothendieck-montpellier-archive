# How the run worked: Q84_10_84_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_10_84_174

Page: cote 84, scan 174. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:14 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=19
2026-12-02 09:08:52 UTC  CROP  P01 P01_c01.jpg scan_box=180,67,513,167 size=700x210
2026-12-02 09:08:52 UTC  CROP  P02 P02_c01.jpg scan_box=306,258,452,342 size=700x403
2026-12-02 09:08:53 UTC  CROP  P03 P03_c01.jpg scan_box=810,250,990,336 size=700x334
2026-12-02 09:08:53 UTC  CROP  P04 P04_c01.jpg scan_box=338,367,439,470 size=686x700
2026-12-02 09:08:53 UTC  CROP  P05 P05_c01.jpg scan_box=851,378,1210,658 size=700x546
2026-12-02 09:08:53 UTC  CROP  P06 P06_c01.jpg scan_box=197,771,766,848 size=700x95
2026-12-02 09:08:53 UTC  CROP  P07 P07_c01.jpg scan_box=270,843,489,914 size=700x227
2026-12-02 09:08:53 UTC  CROP  P08 P08_c01.jpg scan_box=788,799,1034,883 size=700x239
2026-12-02 09:08:54 UTC  CROP  P09 P09_c01.jpg scan_box=580,858,923,926 size=700x139
2026-12-02 09:08:54 UTC  CROP  P10 P10_c01.jpg scan_box=999,878,1209,954 size=700x253
2026-12-02 09:08:54 UTC  CROP  P14 P14_c01.jpg scan_box=405,1179,741,1275 size=700x200
2026-12-02 09:08:54 UTC  CROP  P15 P15_c01.jpg scan_box=350,1450,1093,1568 size=700x111
2026-12-02 09:08:54 UTC  CROP  P16 P16_c01.jpg scan_box=544,1633,785,1752 size=700x346
2026-12-02 09:08:54 UTC  CROP  P17 P17_c01.jpg scan_box=727,1738,934,1831 size=700x314
2026-12-02 09:08:54 UTC  CROP  P18 P18_c01.jpg scan_box=387,2047,663,2149 size=700x259 on=G06
2026-12-02 09:08:55 UTC  CROP  P19 P19_c01.jpg scan_box=672,2172,883,2264 size=700x305 on=G06
2026-12-02 09:08:55 UTC  CROP  P20 P20_c01.jpg scan_box=1310,2143,1664,2314 size=700x338
2026-12-02 09:08:55 UTC  CROP  P20 P20_c02.jpg scan_box=1020,2069,1291,2229 size=700x413
2026-12-02 09:08:55 UTC  CROP  P21 P21_c01.jpg scan_box=1276,364,1672,480 size=700x205
2026-12-02 09:08:55 UTC  CROP  P23 P23_c01.jpg scan_box=44,2228,436,2361 size=700x238
2026-12-02 09:09:47 UTC  CROP  P14 P14_c02.jpg scan_box=459,1331,779,1428 size=700x212
2026-12-02 09:09:48 UTC  CROP  P17 P17_c02.jpg scan_box=727,1562,949,1672 size=700x347
2026-12-02 09:09:48 UTC  CROP  P18 P18_c02.jpg scan_box=340,1908,680,2041 size=700x274 on=page.jpg
2026-12-02 09:09:48 UTC  CROP  P20 P20_c03.jpg scan_box=1536,2169,1634,2249 size=700x571
2026-12-02 09:10:35 UTC  READINGS  places=19 letters=34 seen_sha256=12f6bc257413faaa9f3ff7c915a9d67352eba51955e229dda87de4e40e28504f
2026-12-02 09:11:56 UTC  CROP  P03 P03_c02.jpg scan_box=1164,238,1376,307 size=700x228
2026-12-02 09:11:56 UTC  CROP  P13 P13_c01.jpg scan_box=1118,961,1258,1039 size=700x390
2026-12-02 09:11:56 UTC  CROP  X01 X01_c01.jpg scan_box=294,178,453,259 size=700x357 on=G02
2026-12-02 09:11:56 UTC  CROP  X02 X02_c01.jpg scan_box=297,363,476,472 size=700x426 on=G02
2026-12-02 09:11:56 UTC  CROP  X03 X03_c01.jpg scan_box=1354,1943,1615,2027 size=700x225 on=G05
2026-12-02 09:14:26 UTC  APPLY  places=19 changed=19 page_sha256=d23f861fe0279dab4787cae288c8e30fa1f771e8fa01f424e803ef7741d5c959 answers_sha256=c09793997ff3cf143176cb271a388c8a86084e468cb2bb1d326fbe1631b11a4e unknown_commands=0
2026-12-02 09:14:27 UTC  DONE  all conditions hold
2026-12-02 09:52:00 UTC  DONE  all conditions hold
```
