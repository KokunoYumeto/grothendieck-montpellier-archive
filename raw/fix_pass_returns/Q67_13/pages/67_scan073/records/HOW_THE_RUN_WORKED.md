# How the run worked: Q67_13_67_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_13_67_073

Page: cote 67, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:19:06 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=30
2026-12-02 09:21:10 UTC  CROP  P01 P01_c01.jpg scan_box=938,53,1105,152 size=700x415
2026-12-02 09:21:10 UTC  CROP  P02 P02_c01.jpg scan_box=781,162,993,261 size=700x327
2026-12-02 09:21:10 UTC  CROP  P04 P04_c01.jpg scan_box=703,249,1203,341 size=700x129
2026-12-02 09:21:10 UTC  CROP  P06 P06_c01.jpg scan_box=1215,290,1401,384 size=700x354
2026-12-02 09:21:11 UTC  CROP  P07 P07_c01.jpg scan_box=1366,406,1477,491 size=700x536
2026-12-02 09:21:11 UTC  CROP  P08 P08_c01.jpg scan_box=379,552,652,662 size=700x282
2026-12-02 09:21:11 UTC  CROP  P10 P10_c01.jpg scan_box=767,691,857,753 size=700x482
2026-12-02 09:21:11 UTC  CROP  P11 P11_c01.jpg scan_box=766,661,1439,783 size=700x127
2026-12-02 09:21:11 UTC  CROP  P12 P12_c01.jpg scan_box=585,814,807,914 size=700x315
2026-12-02 09:21:12 UTC  CROP  P13 P13_c01.jpg scan_box=1464,792,1562,882 size=700x643
2026-12-02 09:21:12 UTC  CROP  P14 P14_c01.jpg scan_box=663,890,902,980 size=700x264
2026-12-02 09:21:12 UTC  CROP  P15 P15_c01.jpg scan_box=909,885,1175,992 size=700x282
2026-12-02 09:21:12 UTC  CROP  P16 P16_c01.jpg scan_box=1165,881,1398,970 size=700x267
2026-12-02 09:21:12 UTC  CROP  P18 P18_c01.jpg scan_box=302,1273,456,1340 size=700x305
2026-12-02 09:21:13 UTC  CROP  P20 P20_c01.jpg scan_box=518,1650,819,1733 size=700x193
2026-12-02 09:21:13 UTC  CROP  P21 P21_c01.jpg scan_box=1206,1652,1320,1701 size=700x301
2026-12-02 09:21:13 UTC  CROP  P22 P22_c01.jpg scan_box=808,1721,979,1781 size=700x246
2026-12-02 09:21:13 UTC  CROP  P23 P23_c01.jpg scan_box=346,1997,438,2061 size=700x487
2026-12-02 09:21:14 UTC  CROP  P24 P24_c01.jpg scan_box=921,1943,1537,1996 size=700x60
2026-12-02 09:21:14 UTC  CROP  P25 P25_c01.jpg scan_box=732,2038,1038,2116 size=700x178
2026-12-02 09:21:14 UTC  CROP  P26 P26_c01.jpg scan_box=1165,2051,1458,2118 size=700x160
2026-12-02 09:21:14 UTC  CROP  P27 P27_c01.jpg scan_box=388,2125,720,2191 size=700x139
2026-12-02 09:21:14 UTC  CROP  P28 P28_c01.jpg scan_box=955,2073,1167,2130 size=700x188
2026-12-02 09:21:15 UTC  CROP  P29 P29_c01.jpg scan_box=529,2201,614,2256 size=700x453
2026-12-02 09:21:15 UTC  CROP  P30 P30_c01.jpg scan_box=372,2254,595,2311 size=700x179
2026-12-02 09:23:16 UTC  READINGS  places=25 letters=50 seen_sha256=05ff3be9a8afc311445502ec936038c3a938234f420ff35d49ef9fa1c71dccca
2026-12-02 09:24:30 UTC  CROP  P27 P27_c02.jpg scan_box=801,2088,1170,2139 size=700x97
2026-12-02 09:24:30 UTC  CROP  P28 P28_c02.jpg scan_box=401,2132,716,2186 size=700x120
2026-12-02 09:24:31 UTC  CROP  X01 X01_c01.jpg scan_box=434,726,518,791 size=700x542 on=G02
2026-12-02 09:26:18 UTC  APPLY  places=25 changed=20 page_sha256=63bb25e7858ef0b530b97dd390dbea622aaae0cbc83de68ce1f9dd4ac6d1588e answers_sha256=3a2e213aae7e9eea17322e095942fdc051257ce675e729e5ed9c58e40b31681e unknown_commands=0
2026-12-02 09:26:18 UTC  DONE  all conditions hold
2026-12-02 09:43:21 UTC  APPLY  places=25 changed=20 page_sha256=63bb25e7858ef0b530b97dd390dbea622aaae0cbc83de68ce1f9dd4ac6d1588e answers_sha256=c3f32bcaf048c7c98013a2f4daf768f0ccef088a31b325782e16faf22284ba97 unknown_commands=0
2026-12-02 09:43:21 UTC  DONE  all conditions hold
2026-12-02 09:48:02 UTC  DONE  all conditions hold
```
