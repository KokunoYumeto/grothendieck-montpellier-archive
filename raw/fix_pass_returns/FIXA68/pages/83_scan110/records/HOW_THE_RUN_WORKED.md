# How the run worked: FIXA68_83_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA68_83_110

Page: cote 83, scan 110. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:57:55 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=0
2026-12-01 10:59:10 UTC  CROP  P01 P01_c01.jpg scan_box=978,200,1116,281 size=700x411
2026-12-01 10:59:15 UTC  CROP  P02 P02_c01.jpg scan_box=1373,218,1636,287 size=700x184 on=G01
2026-12-01 10:59:20 UTC  CROP  P02 P02_c02.jpg scan_box=1401,277,1574,336 size=700x239 on=G01
2026-12-01 10:59:23 UTC  CROP  P03 P03_c01.jpg scan_box=608,376,804,462 size=700x307
2026-12-01 10:59:28 UTC  CROP  P04 P04_c01.jpg scan_box=485,444,665,559 size=700x447
2026-12-01 10:59:30 UTC  CROP  P04 P04_c02.jpg scan_box=696,447,914,530 size=700x267
2026-12-01 10:59:31 UTC  CROP  P06 P06_c01.jpg scan_box=239,837,541,928 size=700x211
2026-12-01 10:59:32 UTC  CROP  P08 P08_c01.jpg scan_box=323,1472,418,1539 size=700x494
2026-12-01 10:59:36 UTC  CROP  P09 P09_c01.jpg scan_box=1073,1408,1412,1498 size=700x186
2026-12-01 10:59:39 UTC  CROP  P11 P11_c01.jpg scan_box=239,1623,602,1743 size=700x231 on=page.jpg
2026-12-01 10:59:42 UTC  CROP  P12 P12_c01.jpg scan_box=670,1817,975,1897 size=700x184
2026-12-01 10:59:46 UTC  CROP  P13 P13_c01.jpg scan_box=1027,1814,1282,1899 size=700x233
2026-12-01 10:59:48 UTC  CROP  P15 P15_c01.jpg scan_box=563,2217,954,2302 size=700x152
2026-12-01 10:59:52 UTC  CROP  P16 P16_c01.jpg scan_box=538,2269,1291,2357 size=700x82 on=page.jpg
2026-12-01 10:59:54 UTC  CROP  P17 P17_c01.jpg scan_box=31,781,263,965 size=700x555 on=page.jpg
2026-12-01 11:00:31 UTC  CROP  P05 P05_c01.jpg scan_box=413,632,924,748 size=700x159
2026-12-01 11:00:31 UTC  CROP  P14 P14_c01.jpg scan_box=280,2124,896,2232 size=700x123
2026-12-01 11:00:31 UTC  CROP  P15 P15_c02.jpg scan_box=546,2225,1076,2333 size=700x143 on=page.jpg
2026-12-01 11:00:32 UTC  CROP  P16 P16_c02.jpg scan_box=1251,2257,1674,2357 size=700x165 on=page.jpg
2026-12-01 11:00:32 UTC  CROP  P10 P10_c01.jpg scan_box=717,1543,1064,1639 size=700x194 on=page.jpg
2026-12-01 11:01:33 UTC  READINGS  places=17 letters=27 seen_sha256=a38fb1a19b248479aa4033bb678f7d8f96c34455356136e0e8330a60501779fd
2026-12-01 11:03:05 UTC  CROP  P06 P06_c02.jpg scan_box=245,705,1149,821 size=700x90 on=G03
2026-12-01 11:03:05 UTC  CROP  P15 P15_c03.jpg scan_box=1108,2173,1539,2285 size=700x182 on=page.jpg
2026-12-01 11:05:02 UTC  CROP  P06 P06_c03.jpg scan_box=257,708,375,825 size=700x694 on=G03
2026-12-01 11:05:03 UTC  CROP  P09 P09_c02.jpg scan_box=211,1447,949,1579 size=700x125 on=page.jpg
2026-12-01 11:05:03 UTC  CROP  P16 P16_c03.jpg scan_box=538,2289,949,2357 size=700x116 on=page.jpg
2026-12-01 11:06:20 UTC  APPLY  places=17 changed=6 page_sha256=76458f93e05ff0ccb7487d39b3ff105ce1c9f8f1c5beb43386dadf2fc5e683ac answers_sha256=a3056f7ae4b995fabfc231bbf640809c26fde4fabbaef630d0961cbdff739017 unknown_commands=0
2026-12-01 11:06:50 UTC  DONE  all conditions hold
2026-12-01 15:39:38 UTC  DONE  all conditions hold
```
