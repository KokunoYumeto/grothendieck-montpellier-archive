# How the run worked: Q119_14_119_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_14_119_146

Page: cote 119, scan 146. Written by tools/done.py from out/progress.log, 2026-12-02 19:48:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:37:54 UTC  PLACES  places=22 pictures=3 his=0 placed_by_map=23
2026-12-02 19:39:35 UTC  CROP  P02 P02_c01.jpg scan_box=874,39,1078,126 size=700x299
2026-12-02 19:39:36 UTC  CROP  P03 P03_c01.jpg scan_box=1156,39,1282,114 size=700x417
2026-12-02 19:39:36 UTC  CROP  P04 P04_c01.jpg scan_box=1545,98,1677,194 size=700x509
2026-12-02 19:39:37 UTC  CROP  P05 P05_c01.jpg scan_box=1025,165,1199,237 size=700x290
2026-12-02 19:39:37 UTC  CROP  P06 P06_c01.jpg scan_box=436,214,769,329 size=700x242 on=G01
2026-12-02 19:39:38 UTC  CROP  P07 P07_c01.jpg scan_box=1355,226,1502,287 size=700x290
2026-12-02 19:39:39 UTC  CROP  P09 P09_c01.jpg scan_box=1358,268,1570,366 size=700x324 on=G01
2026-12-02 19:39:39 UTC  CROP  P10 P10_c01.jpg scan_box=1420,336,1550,405 size=700x372 on=G01
2026-12-02 19:39:39 UTC  CROP  P11 P11_c01.jpg scan_box=1123,407,1233,534 size=606x700 on=G01
2026-12-02 19:39:40 UTC  CROP  P12 P12_c01.jpg scan_box=473,499,617,627 size=700x622
2026-12-02 19:39:40 UTC  CROP  P13 P13_c01.jpg scan_box=1016,502,1123,586 size=700x550
2026-12-02 19:39:41 UTC  CROP  P14 P14_c01.jpg scan_box=212,677,600,755 size=700x141
2026-12-02 19:39:41 UTC  CROP  P17 P17_c01.jpg scan_box=202,748,345,835 size=700x426
2026-12-02 19:39:42 UTC  CROP  P18 P18_c01.jpg scan_box=434,756,575,831 size=700x372
2026-12-02 19:39:42 UTC  CROP  P19 P19_c01.jpg scan_box=207,823,502,919 size=700x228 on=G03
2026-12-02 19:39:43 UTC  CROP  P20 P20_c01.jpg scan_box=1029,868,1195,968 size=700x422
2026-12-02 19:39:43 UTC  CROP  P21 P21_c01.jpg scan_box=1206,847,1332,963 size=700x644
2026-12-02 19:39:44 UTC  CROP  P23 P23_c01.jpg scan_box=953,985,1131,1060 size=700x295
2026-12-02 19:39:44 UTC  CROP  P24 P24_c01.jpg scan_box=11,488,254,982 size=344x700 on=page.jpg
2026-12-02 19:39:45 UTC  CROP  P25 P25_c01.jpg scan_box=13,86,220,578 size=295x700 on=page.jpg
2026-12-02 19:39:45 UTC  CROP  P26 P26_c01.jpg scan_box=1388,802,1681,959 size=700x375 on=G03
2026-12-02 19:42:55 UTC  READINGS  places=22 letters=39 seen_sha256=049189b0b3ce6a13a2b138d66aa37ae4c3efc02ade2bba0bc7b0f8b22b7fea04
2026-12-02 19:44:14 UTC  CROP  P23 P23_c02.jpg scan_box=1101,965,1623,1082 size=700x157
2026-12-02 19:44:15 UTC  CROP  P24 P24_c02.jpg scan_box=30,97,134,458 size=202x700 on=page.jpg
2026-12-02 19:44:16 UTC  CROP  P26 P26_c02.jpg scan_box=1543,821,1681,949 size=700x649 on=G03
2026-12-02 19:48:28 UTC  APPLY-STOPPED  rows P19 and P25 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:48:49 UTC  APPLY  places=22 changed=7 page_sha256=04765063f26e80bd2ce28a4affb3f42baa4804d8945f5a11d81e4d16d6eab90e answers_sha256=1198064d8c6a4f822ab9889802178cf663f5671a5732e501480e769fa2f084cc unknown_commands=0
2026-12-02 19:48:49 UTC  DONE  all conditions hold
```
