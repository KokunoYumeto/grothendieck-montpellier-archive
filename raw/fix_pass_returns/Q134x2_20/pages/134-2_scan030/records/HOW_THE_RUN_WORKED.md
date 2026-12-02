# How the run worked: Q134x2_20_134-2_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_20_134-2_030

Page: cote 134-2, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:26:01 UTC  PLACES  places=12 pictures=9 his=0 placed_by_map=49
2026-12-02 13:26:59 UTC  CROP  P01 P01_c01.jpg scan_box=802,25,874,78 size=700x515
2026-12-02 13:26:59 UTC  CROP  P05 P05_c01.jpg scan_box=1121,178,1271,256 size=700x364
2026-12-02 13:26:59 UTC  CROP  P06 P06_c01.jpg scan_box=1318,199,1380,254 size=700x621
2026-12-02 13:26:59 UTC  CROP  P15 P15_c01.jpg scan_box=632,568,715,616 size=700x405
2026-12-02 13:26:59 UTC  CROP  P17 P17_c01.jpg scan_box=902,835,1242,914 size=700x163
2026-12-02 13:27:00 UTC  CROP  P19 P19_c01.jpg scan_box=1576,857,1643,904 size=700x491
2026-12-02 13:27:00 UTC  CROP  P27 P27_c01.jpg scan_box=1140,1311,1367,1384 size=700x225
2026-12-02 13:27:00 UTC  CROP  P32 P32_c01.jpg scan_box=1341,1475,1421,1541 size=700x578
2026-12-02 13:27:00 UTC  CROP  P39 P39_c01.jpg scan_box=1642,1648,1672,1693 size=467x700
2026-12-02 13:27:01 UTC  CROP  P47 P47_c01.jpg scan_box=1469,2003,1656,2073 size=700x262
2026-12-02 13:27:01 UTC  CROP  P48 P48_c01.jpg scan_box=384,2128,465,2175 size=700x406
2026-12-02 13:27:01 UTC  CROP  P50 P50_c01.jpg scan_box=36,296,253,733 size=348x700 on=page.jpg
2026-12-02 13:27:54 UTC  CROP  P50 P50_c02.jpg scan_box=20,432,325,737 size=700x700 on=page.jpg
2026-12-02 13:28:30 UTC  READINGS  places=12 letters=12 seen_sha256=7f92fcf917aa8c8b9d4226a57d4e6680c2fdccd3ffd6c8ee3a1d8ed21489c0b2
2026-12-02 13:30:38 UTC  CROP  X01 X01_c01.jpg scan_box=690,87,762,149 size=700x603 on=G02
2026-12-02 13:30:39 UTC  CROP  X02 X02_c01.jpg scan_box=1269,910,1481,955 size=700x149 on=G04
2026-12-02 13:30:39 UTC  CROP  X03 X03_c01.jpg scan_box=222,1054,521,1116 size=700x145 on=G05
2026-12-02 13:32:13 UTC  APPLY  places=12 changed=12 page_sha256=57aae38fb43406fb9f67851578a78b36351e373810124fe950fcf05a60277009 answers_sha256=8cb5e355b0cc099ee4a9f2c4fda0c29d3e3ee5917d6c1a3002f31fae80189837 unknown_commands=0
2026-12-02 13:32:13 UTC  DONE  all conditions hold
2026-12-02 14:19:21 UTC  DONE  all conditions hold
```
