# How the run worked: Q150s_01_150_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150s_01_150_003

Page: cote 150, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 16:33:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 16 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 5 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 9 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: P52 (none (G03 x0.57)).

## The log

```
2026-12-02 15:34:46 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=63
2026-12-02 15:36:43 UTC  CROP  P02 P02_c01.jpg scan_box=1038,157,1226,243 size=700x320 on=G01
2026-12-02 15:36:43 UTC  CROP  P11 P11_c01.jpg scan_box=840,730,1104,794 size=700x170 on=G01
2026-12-02 15:36:43 UTC  CROP  P12 P12_c01.jpg scan_box=987,823,1415,889 size=700x108 on=G01
2026-12-02 15:36:43 UTC  CROP  P13 P13_c01.jpg scan_box=503,871,906,938 size=700x116 on=G02
2026-12-02 15:36:44 UTC  CROP  P15 P15_c01.jpg scan_box=679,1013,995,1078 size=700x144 on=G02
2026-12-02 15:36:44 UTC  CROP  P19 P19_c01.jpg scan_box=900,1373,1277,1446 size=700x136 on=G04
2026-12-02 15:36:44 UTC  CROP  P21 P21_c01.jpg scan_box=167,1423,263,1486 size=700x459 on=G04
2026-12-02 15:36:44 UTC  CROP  P22 P22_c01.jpg scan_box=757,1391,1053,1482 size=700x215 on=G04
2026-12-02 15:36:44 UTC  CROP  P33 P33_c01.jpg scan_box=1610,161,2072,263 size=700x155 on=G01
2026-12-02 15:36:44 UTC  CROP  P35 P35_c01.jpg scan_box=1990,259,2307,360 size=700x223 on=G01
2026-12-02 15:36:45 UTC  CROP  P37 P37_c01.jpg scan_box=2092,487,2537,592 size=700x165 on=G01
2026-12-02 15:36:45 UTC  CROP  P40 P40_c01.jpg scan_box=1573,690,2033,753 size=700x96 on=G01
2026-12-02 15:36:45 UTC  CROP  P41 P41_c01.jpg scan_box=1810,714,2174,827 size=700x217 on=G01
2026-12-02 15:36:45 UTC  CROP  P42 P42_c01.jpg scan_box=1784,855,1970,939 size=700x316 on=G01
2026-12-02 15:37:22 UTC  CROP  P40 P40_c02.jpg scan_box=2299,678,2543,755 size=700x221 on=G01
2026-12-02 15:37:22 UTC  CROP  P45 P45_c01.jpg scan_box=1498,1197,1923,1270 size=700x120 on=G02
2026-12-02 15:37:22 UTC  CROP  P47 P47_c01.jpg scan_box=2354,1178,2519,1242 size=700x272 on=G02
2026-12-02 15:37:22 UTC  CROP  P49 P49_c01.jpg scan_box=1825,1242,2042,1312 size=700x226 on=G02
2026-12-02 15:37:23 UTC  CROP  P50 P50_c01.jpg scan_box=2037,1231,2260,1303 size=700x226 on=G02
2026-12-02 15:37:23 UTC  CROP  P58 P58_c01.jpg scan_box=1691,1609,2009,1681 size=700x158 on=G04
2026-12-02 15:37:23 UTC  CROP  P59 P59_c01.jpg scan_box=2163,1579,2540,1675 size=700x178 on=G04
2026-12-02 15:37:23 UTC  CROP  P62 P62_c01.jpg scan_box=1962,1753,2540,1819 size=700x80 on=G04
2026-12-02 15:37:23 UTC  CROP  P64 P64_c01.jpg scan_box=108,493,427,571 size=700x171 on=G01
2026-12-02 15:37:23 UTC  CROP  P65 P65_c01.jpg scan_box=104,643,192,716 size=700x581 on=G01
2026-12-02 15:37:24 UTC  CROP  P66 P66_c01.jpg scan_box=2040,48,2545,226 size=700x247 on=G01
2026-12-02 15:37:24 UTC  CROP  P67 P67_c01.jpg scan_box=1424,57,1905,143 size=700x125 on=G01
2026-12-02 15:38:17 UTC  CROP  P14 P14_c01.jpg scan_box=143,960,448,1013 size=700x122 on=G02
2026-12-02 15:38:17 UTC  CROP  P62 P62_c02.jpg scan_box=2071,1760,2316,1817 size=700x163 on=G04
2026-12-02 15:38:17 UTC  CROP  P03 P03_c01.jpg scan_box=555,196,935,258 size=700x114 on=G01
2026-12-02 15:38:18 UTC  CROP  P09 P09_c01.jpg scan_box=1218,562,1460,646 size=700x243 on=G01
2026-12-02 15:39:47 UTC  READINGS  places=27 letters=30 seen_sha256=3ef8d5c39f321ea313ee4b414c24d34bacddb4b56688c80ce0becef95291c29c
2026-12-02 15:46:25 UTC  APPLY  places=27 changed=23 page_sha256=86e68542dda24f09cb05afa81910a2797faf0787370145824a19b9ccf0efcdfa answers_sha256=5f28be612455aef59d0f2d6963085b122927f23c7345fa8e37a8da75a5a23879 unknown_commands=0
2026-12-02 15:46:25 UTC  DONE  all conditions hold
2026-12-02 16:30:32 UTC  APPLY  places=27 changed=23 page_sha256=c9138f366c6652e3138a2b4c51b6dcfb770cc281b8073a961650b312203bb97d answers_sha256=1edd5dd0b6eae688f0fdaa8188bb551e797e705da012bf85e6373aaa0fd38140 unknown_commands=0
2026-12-02 16:30:33 UTC  DONE  all conditions hold
2026-12-02 16:33:28 UTC  DONE  all conditions hold
```
