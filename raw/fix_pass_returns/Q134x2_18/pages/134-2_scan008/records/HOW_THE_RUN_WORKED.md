# How the run worked: Q134x2_18_134-2_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_18_134-2_008

Page: cote 134-2, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: P11 (none (G02 x1.00)).

## The log

```
2026-12-02 12:25:30 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=24
2026-12-02 12:26:42 UTC  CROP  P02 P02_c01.jpg scan_box=1521,211,1594,268 size=700x547
2026-12-02 12:26:42 UTC  CROP  P05 P05_c01.jpg scan_box=1168,392,1356,448 size=700x209
2026-12-02 12:26:42 UTC  CROP  P06 P06_c01.jpg scan_box=1459,451,1681,503 size=700x164
2026-12-02 12:26:42 UTC  CROP  P08 P08_c01.jpg scan_box=1023,506,1080,560 size=700x663
2026-12-02 12:26:43 UTC  CROP  P12 P12_c01.jpg scan_box=673,632,879,709 size=700x262
2026-12-02 12:26:43 UTC  CROP  P13 P13_c01.jpg scan_box=327,696,614,784 size=700x215
2026-12-02 12:26:43 UTC  CROP  P15 P15_c01.jpg scan_box=1384,890,1672,961 size=700x173
2026-12-02 12:26:43 UTC  CROP  P17 P17_c01.jpg scan_box=933,1213,1020,1272 size=700x475
2026-12-02 12:26:44 UTC  CROP  P18 P18_c01.jpg scan_box=231,1337,302,1395 size=700x572
2026-12-02 12:26:44 UTC  CROP  P19 P19_c01.jpg scan_box=207,1441,596,1588 size=700x265
2026-12-02 12:26:44 UTC  CROP  P20 P20_c01.jpg scan_box=378,1583,522,1656 size=700x355
2026-12-02 12:26:44 UTC  CROP  P21 P21_c01.jpg scan_box=658,1651,1044,1745 size=700x170
2026-12-02 12:26:44 UTC  CROP  P22 P22_c01.jpg scan_box=1312,1721,1657,1794 size=700x148
2026-12-02 12:26:45 UTC  CROP  P23 P23_c01.jpg scan_box=696,1850,1199,2012 size=700x225
2026-12-02 12:26:45 UTC  CROP  P24 P24_c01.jpg scan_box=1242,2086,1664,2218 size=700x219
2026-12-02 12:26:45 UTC  CROP  P25 P25_c01.jpg scan_box=59,813,387,1077 size=700x563 on=page.jpg
2026-12-02 12:28:43 UTC  READINGS  places=17 letters=32 seen_sha256=6b119cd0b8ac8cd1f33b57084e62d0c7973cb52a312013054cc9329ccee4c085
2026-12-02 12:30:15 UTC  CROP  P25 P25_c02.jpg scan_box=252,842,341,916 size=700x582 on=G03
2026-12-02 12:30:15 UTC  CROP  X01 X01_c01.jpg scan_box=208,705,331,794 size=700x507 on=G02
2026-12-02 12:30:15 UTC  CROP  X02 X02_c01.jpg scan_box=222,879,335,998 size=665x700 on=G03
2026-12-02 12:30:16 UTC  CROP  X03 X03_c01.jpg scan_box=1355,723,1600,782 size=700x169 on=G02
2026-12-02 12:33:26 UTC  APPLY  places=17 changed=10 page_sha256=f8cd4bfd1d4dffd98c71f3ce17f551da5ea99ce511f6cd9ef5964e328ab4acc2 answers_sha256=c42c27c27fe75322a63b7f18b9133075efeb8a377bfcadcf91e5dd5b4226bef0 unknown_commands=0
2026-12-02 12:33:26 UTC  DONE  all conditions hold
2026-12-02 12:34:53 UTC  DONE  all conditions hold
2026-12-02 13:03:53 UTC  APPLY  places=17 changed=11 page_sha256=5a55f5172af8b28679b2fb8a807291036e9aaa781ef76fc7f92e57dc4ac80113 answers_sha256=d3c23d3405f64728da0cc129f05ecaec4b80b674882235c40ba0f546232a5b4f unknown_commands=1
2026-12-02 13:03:53 UTC  DONE  all conditions hold
2026-12-02 13:04:30 UTC  APPLY  places=17 changed=11 page_sha256=e3675fc1e65613efd5fc31079063bd94252f7c16432f6296cf67f8284e72064a answers_sha256=8e0b4b6b4d3be06b711f54f8d5b18d92780ad5206bf81ce41316f2fe67d310c1 unknown_commands=0
2026-12-02 13:04:31 UTC  DONE  all conditions hold
2026-12-02 13:06:39 UTC  DONE  all conditions hold
```
