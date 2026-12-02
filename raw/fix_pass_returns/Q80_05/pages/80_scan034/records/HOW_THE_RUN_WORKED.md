# How the run worked: Q80_05_80_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_05_80_034

Page: cote 80, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:33 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=21
2026-12-02 12:59:30 UTC  CROP  P01 P01_c01.jpg scan_box=1223,77,1425,142 size=700x225
2026-12-02 12:59:31 UTC  CROP  P03 P03_c01.jpg scan_box=417,330,621,428 size=700x336
2026-12-02 12:59:31 UTC  CROP  P05 P05_c01.jpg scan_box=1085,627,1286,848 size=637x700
2026-12-02 12:59:32 UTC  CROP  P05 P05_c02.jpg scan_box=1259,664,1648,947 size=700x509
2026-12-02 12:59:33 UTC  CROP  P06 P06_c01.jpg scan_box=819,1009,1430,1168 size=700x182
2026-12-02 12:59:34 UTC  CROP  P07 P07_c01.jpg scan_box=1017,1163,1269,1294 size=700x364
2026-12-02 12:59:35 UTC  CROP  P08 P08_c01.jpg scan_box=534,1329,650,1407 size=700x471
2026-12-02 12:59:36 UTC  CROP  P09 P09_c01.jpg scan_box=401,1418,719,1506 size=700x194
2026-12-02 12:59:37 UTC  CROP  P12 P12_c01.jpg scan_box=196,1638,796,1769 size=700x153
2026-12-02 12:59:38 UTC  CROP  P17 P17_c01.jpg scan_box=1168,1863,1485,1957 size=700x208
2026-12-02 12:59:39 UTC  CROP  P18 P18_c01.jpg scan_box=596,2056,1011,2209 size=700x258
2026-12-02 12:59:40 UTC  CROP  P19 P19_c01.jpg scan_box=207,2214,591,2349 size=700x246
2026-12-02 12:59:40 UTC  CROP  P20 P20_c01.jpg scan_box=1019,2242,1167,2321 size=700x374
2026-12-02 12:59:41 UTC  CROP  P22 P22_c01.jpg scan_box=11,1181,207,1822 size=214x700 on=page.jpg
2026-12-02 12:59:42 UTC  CROP  P23 P23_c01.jpg scan_box=11,600,211,1225 size=224x700 on=page.jpg
2026-12-02 13:07:23 UTC  CROP  X01 X01_c01.jpg scan_box=676,1885,956,1988 size=700x258 on=G04
2026-12-02 13:07:23 UTC  CROP  P20 P20_c02.jpg scan_box=1476,167,1608,235 size=700x361 on=G01
2026-12-02 13:07:24 UTC  CROP  P20 P20_c03.jpg scan_box=1202,1980,1299,2060 size=700x577 on=G04
2026-12-02 13:07:25 UTC  CROP  P04 P04_c01.jpg scan_box=248,553,376,630 size=700x421
2026-12-02 13:08:58 UTC  READINGS  places=15 letters=30 seen_sha256=500232fb0dad590a0a10efa991d164d5ee412118f65bbaa955dea77b9720fb1c
2026-12-02 13:09:56 UTC  CROP  P23 P23_c02.jpg scan_box=1238,2064,1659,2235 size=700x284 on=G04
2026-12-02 13:09:56 UTC  CROP  P22 P22_c02.jpg scan_box=15,1555,115,1758 size=345x700 on=page.jpg
2026-12-02 13:13:03 UTC  APPLY  places=15 changed=5 page_sha256=859524ac1c8146585190507727cc50ee32222a6211f35b5fabd1ea714dfdc06c answers_sha256=12b877e9eccccf5926402b9f64b677d0fd30bb76af7d1eaeb8f7a54eeeb2d8a7 unknown_commands=0
2026-12-02 13:13:03 UTC  DONE  all conditions hold
2026-12-02 13:29:20 UTC  DONE  all conditions hold
```
