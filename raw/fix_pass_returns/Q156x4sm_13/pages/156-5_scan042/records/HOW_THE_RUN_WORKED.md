# How the run worked: Q156x4sm_13_156-5_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4sm_13_156-5_042

Page: cote 156-5, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:04 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=31
2026-12-02 15:48:30 UTC  CROP  P05 P05_c01.jpg scan_box=1135,567,1442,684 size=700x267
2026-12-02 15:48:30 UTC  CROP  P13 P13_c01.jpg scan_box=1147,1299,1380,1419 size=700x361
2026-12-02 15:48:30 UTC  CROP  P15 P15_c01.jpg scan_box=546,1694,785,1790 size=700x281
2026-12-02 15:48:31 UTC  CROP  P15 P15_c02.jpg scan_box=1006,1662,1120,1912 size=319x700
2026-12-02 15:48:31 UTC  CROP  P16 P16_c01.jpg scan_box=295,1991,469,2070 size=700x318
2026-12-02 15:48:31 UTC  CROP  P17 P17_c01.jpg scan_box=476,1972,564,2055 size=700x660
2026-12-02 15:48:31 UTC  CROP  P18 P18_c01.jpg scan_box=666,1952,778,2032 size=700x500
2026-12-02 15:48:31 UTC  CROP  P19 P19_c01.jpg scan_box=781,1952,873,2029 size=700x586
2026-12-02 15:48:31 UTC  CROP  P20 P20_c01.jpg scan_box=1160,1903,1253,1992 size=700x670
2026-12-02 15:48:31 UTC  CROP  P21 P21_c01.jpg scan_box=283,2065,403,2161 size=700x560
2026-12-02 15:48:32 UTC  CROP  P22 P22_c01.jpg scan_box=820,2083,906,2164 size=700x659
2026-12-02 15:48:32 UTC  CROP  P23 P23_c01.jpg scan_box=1456,2036,1555,2126 size=700x636
2026-12-02 15:48:32 UTC  CROP  P24 P24_c01.jpg scan_box=777,2170,873,2245 size=700x547
2026-12-02 15:48:32 UTC  CROP  P25 P25_c01.jpg scan_box=1315,2126,1405,2206 size=700x622
2026-12-02 15:48:32 UTC  CROP  P26 P26_c01.jpg scan_box=306,2258,412,2338 size=700x528
2026-12-02 15:48:32 UTC  CROP  P27 P27_c01.jpg scan_box=1209,2208,1294,2289 size=700x667
2026-12-02 15:48:33 UTC  CROP  P28 P28_c01.jpg scan_box=1360,2145,1665,2264 size=700x273
2026-12-02 15:48:33 UTC  CROP  P29 P29_c01.jpg scan_box=466,2288,564,2358 size=700x500
2026-12-02 15:48:33 UTC  CROP  P30 P30_c01.jpg scan_box=568,2289,773,2356 size=700x229
2026-12-02 15:48:33 UTC  CROP  P31 P31_c01.jpg scan_box=1091,2276,1286,2358 size=700x294
2026-12-02 15:48:33 UTC  CROP  P32 P32_c01.jpg scan_box=1292,989,1669,1223 size=700x434 on=G03
2026-12-02 15:48:33 UTC  CROP  X01 X01_c01.jpg scan_box=949,909,1097,1027 size=700x558 on=G03
2026-12-02 15:48:34 UTC  CROP  X02 X02_c01.jpg scan_box=982,1563,1182,1639 size=700x266 on=G05
2026-12-02 15:50:41 UTC  READINGS  places=20 letters=36 seen_sha256=4cb900c2374d7d983bc782d09ad709a4400c7910dc352c97fbb0c5b04d8cd526
2026-12-02 15:53:38 UTC  APPLY  places=20 changed=5 page_sha256=dcf6ccb3014417c9de3c09f6317bb9c23b9e57f8a775e125be41128d21c77185 answers_sha256=1f669ae89fed85e47e57dad5602df983976eb26e928def010f55ef5f22860e26 unknown_commands=0
2026-12-02 15:53:38 UTC  DONE  all conditions hold
```
