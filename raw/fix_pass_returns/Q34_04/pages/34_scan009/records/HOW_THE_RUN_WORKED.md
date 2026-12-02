# How the run worked: Q34_04_34_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_04_34_009

Page: cote 34, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:37 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=25
2026-12-02 11:58:52 UTC  CROP  P01 P01_c01.jpg scan_box=1086,77,1164,137 size=700x538
2026-12-02 11:58:52 UTC  CROP  P02 P02_c01.jpg scan_box=485,197,601,248 size=700x308
2026-12-02 11:58:52 UTC  CROP  P03 P03_c01.jpg scan_box=945,121,1258,222 size=700x226
2026-12-02 11:58:53 UTC  CROP  P04 P04_c01.jpg scan_box=407,597,624,692 size=700x306
2026-12-02 11:58:53 UTC  CROP  P06 P06_c01.jpg scan_box=1393,703,1560,776 size=700x306
2026-12-02 11:58:53 UTC  CROP  P06 P06_c02.jpg scan_box=253,807,520,883 size=700x199
2026-12-02 11:58:53 UTC  CROP  P07 P07_c01.jpg scan_box=537,799,876,887 size=700x182
2026-12-02 11:58:53 UTC  CROP  P08 P08_c01.jpg scan_box=1024,796,1177,866 size=700x320
2026-12-02 11:58:54 UTC  CROP  P09 P09_c01.jpg scan_box=1156,881,1618,977 size=700x145
2026-12-02 11:58:54 UTC  CROP  P10 P10_c01.jpg scan_box=548,1071,906,1155 size=700x164
2026-12-02 11:58:54 UTC  CROP  P10 P10_c02.jpg scan_box=910,1071,1278,1156 size=700x162
2026-12-02 11:58:54 UTC  CROP  P14 P14_c01.jpg scan_box=483,1582,676,1668 size=700x312
2026-12-02 11:58:54 UTC  CROP  P18 P18_c01.jpg scan_box=993,1832,1168,1909 size=700x308
2026-12-02 11:58:55 UTC  CROP  P20 P20_c01.jpg scan_box=1157,1867,1441,1988 size=700x298
2026-12-02 11:58:55 UTC  CROP  P22 P22_c01.jpg scan_box=522,2032,639,2105 size=700x437
2026-12-02 11:58:55 UTC  CROP  P23 P23_c01.jpg scan_box=621,2041,700,2100 size=700x523
2026-12-02 11:58:55 UTC  CROP  P25 P25_c01.jpg scan_box=1328,2029,1597,2106 size=700x200
2026-12-02 12:00:31 UTC  READINGS  places=15 letters=29 seen_sha256=ab925b5584b06cb248f94a3cb84258eea7c959ad8b6b8a68ec03b6f21e525fdb
2026-12-02 12:02:31 UTC  CROP  X01 X01_c01.jpg scan_box=527,329,1188,409 size=700x85 on=page.jpg
2026-12-02 12:03:32 UTC  APPLY  places=15 changed=6 page_sha256=523a28450d999099cbb0b67d70180ab500d9e5ed98633e371652efbe083cdac7 answers_sha256=132b13732fec98e401f240c1bd492978d88f8757182e53083921690601ae54d0 unknown_commands=0
2026-12-02 12:03:32 UTC  DONE  all conditions hold
2026-12-02 12:06:54 UTC  DONE  all conditions hold
```
