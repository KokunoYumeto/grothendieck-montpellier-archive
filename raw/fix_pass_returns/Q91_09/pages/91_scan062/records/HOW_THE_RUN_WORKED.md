# How the run worked: Q91_09_91_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_09_91_062

Page: cote 91, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:39 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=19
2026-12-02 12:35:30 UTC  CROP  P01 P01_c01.jpg scan_box=368,98,614,173 size=700x213
2026-12-02 12:35:30 UTC  CROP  P04 P04_c01.jpg scan_box=831,270,1008,351 size=700x320
2026-12-02 12:35:31 UTC  CROP  P05 P05_c01.jpg scan_box=1030,423,1158,536 size=700x618
2026-12-02 12:35:31 UTC  CROP  P06 P06_c01.jpg scan_box=1221,669,1432,736 size=700x222
2026-12-02 12:35:31 UTC  CROP  P07 P07_c01.jpg scan_box=834,757,1219,857 size=700x182
2026-12-02 12:35:31 UTC  CROP  P07 P07_c02.jpg scan_box=1094,876,1519,955 size=700x130
2026-12-02 12:35:31 UTC  CROP  P08 P08_c01.jpg scan_box=406,993,662,1080 size=700x238
2026-12-02 12:35:31 UTC  CROP  P10 P10_c01.jpg scan_box=1027,1090,1581,1168 size=700x99
2026-12-02 12:35:32 UTC  CROP  P14 P14_c01.jpg scan_box=545,1363,791,1466 size=700x293
2026-12-02 12:35:32 UTC  CROP  P16 P16_c01.jpg scan_box=453,1670,746,1762 size=700x220
2026-12-02 12:35:32 UTC  CROP  P16 P16_c02.jpg scan_box=977,1729,1266,1780 size=700x124
2026-12-02 12:35:32 UTC  CROP  P16 P16_c03.jpg scan_box=481,1822,853,1883 size=700x115
2026-12-02 12:35:32 UTC  CROP  P17 P17_c01.jpg scan_box=1219,1978,1435,2033 size=700x178
2026-12-02 12:35:32 UTC  CROP  P18 P18_c01.jpg scan_box=1463,1967,1759,2041 size=700x175
2026-12-02 12:35:33 UTC  CROP  P21 P21_c01.jpg scan_box=0,0,369,639 size=404x700 on=page.jpg
2026-12-02 12:35:57 UTC  CROP  P21 P21_c02.jpg scan_box=35,1691,381,2068 size=642x700 on=page.jpg
2026-12-02 12:36:43 UTC  READINGS  places=14 letters=26 seen_sha256=927d88ff84f57e27d4c6563ded30734c306c5a2da2244e34f3f2a1214a07fc5e
2026-12-02 12:38:22 UTC  CROP  X01 X01_c01.jpg scan_box=842,2066,1178,2169 size=700x215 on=G06
2026-12-02 12:41:06 UTC  APPLY  places=14 changed=7 page_sha256=5f72cae2f48d88e1a5848566f158062c43f9201e1b85cf997707ff262b36811a answers_sha256=d5aabc8a5a4b1e30f9df24bac9dc76c928bcc40e846fc5adb9d039bd270e6313 unknown_commands=0
2026-12-02 12:41:06 UTC  DONE  all conditions hold
2026-12-02 12:57:44 UTC  APPLY  places=14 changed=7 page_sha256=5f72cae2f48d88e1a5848566f158062c43f9201e1b85cf997707ff262b36811a answers_sha256=a2c5cb354928dc128e83bab96c384aace90ae6f22f60877bd62f37d470bc6bdd unknown_commands=0
2026-12-02 12:57:44 UTC  DONE  all conditions hold
2026-12-02 13:12:55 UTC  DONE  all conditions hold
```
