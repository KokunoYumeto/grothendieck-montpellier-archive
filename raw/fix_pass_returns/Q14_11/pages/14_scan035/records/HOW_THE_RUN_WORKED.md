# How the run worked: Q14_11_14_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_11_14_035

Page: cote 14, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 12:39:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:09 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=19
2026-12-02 12:21:26 UTC  CROP  P03 P03_c01.jpg scan_box=575,233,705,323 size=700x485
2026-12-02 12:21:26 UTC  CROP  P04 P04_c01.jpg scan_box=992,410,1304,491 size=700x182
2026-12-02 12:21:26 UTC  CROP  P05 P05_c01.jpg scan_box=1045,599,1322,693 size=700x238
2026-12-02 12:21:27 UTC  CROP  P06 P06_c01.jpg scan_box=1502,596,1593,678 size=700x631
2026-12-02 12:21:27 UTC  CROP  P07 P07_c01.jpg scan_box=1191,684,1274,743 size=700x498
2026-12-02 12:21:27 UTC  CROP  P08 P08_c01.jpg scan_box=873,765,1121,835 size=700x198 on=G02
2026-12-02 12:21:27 UTC  CROP  P09 P09_c01.jpg scan_box=720,902,861,1015 size=700x561
2026-12-02 12:21:28 UTC  CROP  P10 P10_c01.jpg scan_box=1275,1005,1628,1110 size=700x208
2026-12-02 12:21:28 UTC  CROP  P12 P12_c01.jpg scan_box=434,1244,730,1352 size=700x255
2026-12-02 12:21:28 UTC  CROP  P16 P16_c01.jpg scan_box=598,1641,1121,1717 size=700x102
2026-12-02 12:21:28 UTC  CROP  P17 P17_c01.jpg scan_box=1180,1684,1553,1762 size=700x146
2026-12-02 12:21:29 UTC  CROP  P18 P18_c01.jpg scan_box=1076,1787,1303,1854 size=700x207
2026-12-02 12:21:29 UTC  CROP  P19 P19_c01.jpg scan_box=729,1863,948,1951 size=700x281 on=G05
2026-12-02 12:21:29 UTC  CROP  P19 P19_c02.jpg scan_box=1073,1862,1266,1947 size=700x308 on=G05
2026-12-02 12:21:29 UTC  CROP  P20 P20_c01.jpg scan_box=310,2054,599,2127 size=700x177
2026-12-02 12:22:14 UTC  CROP  P02 P02_c01.jpg scan_box=819,78,998,147 size=700x270
2026-12-02 12:22:14 UTC  CROP  P03 P03_c02.jpg scan_box=871,223,1091,325 size=700x325
2026-12-02 12:22:14 UTC  CROP  P05 P05_c02.jpg scan_box=715,594,1034,685 size=700x200
2026-12-02 12:22:15 UTC  CROP  P16 P16_c02.jpg scan_box=1112,1629,1550,1709 size=700x128
2026-12-02 12:22:15 UTC  CROP  P11 P11_c01.jpg scan_box=1317,1093,1602,1177 size=700x206
2026-12-02 12:22:15 UTC  CROP  P20 P20_c02.jpg scan_box=1450,1950,1648,2033 size=700x293
2026-12-02 12:22:41 UTC  READINGS  places=19 letters=35 seen_sha256=be216164f0a000c01793994c9462963c013e67ac8f351ede01821daed8100c97
2026-12-02 12:25:00 UTC  APPLY  places=19 changed=6 page_sha256=76706a0fda6f8e433465067cccc111dfdd57c14ad76161a7dc31b2947fb6b597 answers_sha256=5208a940106f5c68f6a8e8c25b4b1e7890f02d2f108c89eefde0cfba9757ddc8 unknown_commands=0
2026-12-02 12:25:01 UTC  DONE  all conditions hold
2026-12-02 12:38:33 UTC  DONE  all conditions hold
2026-12-02 12:39:42 UTC  DONE  all conditions hold
```
