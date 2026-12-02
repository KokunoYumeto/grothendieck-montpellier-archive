# How the run worked: Q149s_02_149_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_02_149_031

Page: cote 149, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:00 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=14
2026-12-02 15:47:14 UTC  CROP  P01 P01_c01.jpg scan_box=1131,17,1500,121 size=700x197
2026-12-02 15:47:14 UTC  CROP  P02 P02_c01.jpg scan_box=488,552,837,686 size=700x269
2026-12-02 15:47:14 UTC  CROP  P03 P03_c01.jpg scan_box=302,697,761,826 size=700x197
2026-12-02 15:47:14 UTC  CROP  P04 P04_c01.jpg scan_box=958,688,1407,819 size=700x204
2026-12-02 15:47:14 UTC  CROP  P04 P04_c02.jpg scan_box=1396,683,1670,795 size=700x286
2026-12-02 15:47:15 UTC  CROP  P05 P05_c01.jpg scan_box=439,1079,649,1189 size=700x367
2026-12-02 15:47:15 UTC  CROP  P06 P06_c01.jpg scan_box=843,1034,1065,1156 size=700x385
2026-12-02 15:47:15 UTC  CROP  P07 P07_c01.jpg scan_box=1219,1033,1464,1147 size=700x326
2026-12-02 15:47:15 UTC  CROP  P07 P07_c02.jpg scan_box=1463,1024,1652,1145 size=700x448
2026-12-02 15:47:15 UTC  CROP  P08 P08_c01.jpg scan_box=507,1447,591,1529 size=700x683
2026-12-02 15:47:15 UTC  CROP  P09 P09_c01.jpg scan_box=281,1515,917,1664 size=700x164
2026-12-02 15:47:16 UTC  CROP  P10 P10_c01.jpg scan_box=471,1652,1004,1804 size=700x200
2026-12-02 15:47:16 UTC  CROP  P11 P11_c01.jpg scan_box=245,1863,739,2014 size=700x214
2026-12-02 15:47:16 UTC  CROP  P14 P14_c01.jpg scan_box=1063,2237,1242,2293 size=700x219
2026-12-02 15:47:16 UTC  CROP  X01 X01_c01.jpg scan_box=822,1880,999,2004 size=700x490 on=G05
2026-12-02 15:48:45 UTC  READINGS  places=13 letters=21 seen_sha256=d2e26326517f8de96e142af962316b6d9676519b1321385492dee01aeb16acf3
2026-12-02 15:50:00 UTC  CROP  P01 P01_c02.jpg scan_box=1118,66,1320,127 size=700x211
2026-12-02 15:51:39 UTC  APPLY  places=13 changed=7 page_sha256=e39f44ed97699af833569e0494b3741f476bf5a48b9d6cd2aadc05b9d716e037 answers_sha256=aaed64a074ef3d132c158996a3a6ade803b94150762bf0312b4314ecbc9dbf00 unknown_commands=0
2026-12-02 15:51:39 UTC  DONE  all conditions hold
```
