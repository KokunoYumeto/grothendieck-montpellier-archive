# How the run worked: P79_16_79_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_16_79_202

Page: cote 79, scan 202. Written by tools/done.py from out/progress.log, 2026-12-02 08:36:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:27:23 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=15
2026-12-02 08:28:33 UTC  CROP  P01 P01_c01.jpg scan_box=1453,66,1582,139 size=700x396
2026-12-02 08:28:33 UTC  CROP  P02 P02_c01.jpg scan_box=1040,126,1296,196 size=700x191
2026-12-02 08:28:34 UTC  CROP  P03 P03_c01.jpg scan_box=1003,307,1163,375 size=700x298
2026-12-02 08:28:34 UTC  CROP  P03 P03_c02.jpg scan_box=1269,289,1347,363 size=700x664
2026-12-02 08:28:34 UTC  CROP  P03 P03_c03.jpg scan_box=897,390,1233,478 size=700x183
2026-12-02 08:28:34 UTC  CROP  P04 P04_c01.jpg scan_box=466,677,824,762 size=700x166
2026-12-02 08:28:34 UTC  CROP  P05 P05_c01.jpg scan_box=1154,676,1639,742 size=700x95
2026-12-02 08:28:34 UTC  CROP  P07 P07_c01.jpg scan_box=683,1122,877,1207 size=700x307
2026-12-02 08:28:35 UTC  CROP  P07 P07_c02.jpg scan_box=925,1116,1041,1191 size=700x453
2026-12-02 08:28:35 UTC  CROP  P09 P09_c01.jpg scan_box=282,1517,548,1618 size=700x266
2026-12-02 08:28:35 UTC  CROP  P10 P10_c01.jpg scan_box=804,1554,1161,1634 size=700x157
2026-12-02 08:28:35 UTC  CROP  P11 P11_c01.jpg scan_box=540,1812,1008,1911 size=700x148
2026-12-02 08:28:35 UTC  CROP  P12 P12_c01.jpg scan_box=582,1878,947,1988 size=700x211
2026-12-02 08:28:35 UTC  CROP  P12 P12_c02.jpg scan_box=909,1937,1227,2027 size=700x198
2026-12-02 08:28:35 UTC  CROP  P12 P12_c03.jpg scan_box=1090,2005,1301,2080 size=700x249
2026-12-02 08:28:36 UTC  CROP  P13 P13_c01.jpg scan_box=305,2115,457,2202 size=700x401
2026-12-02 08:28:36 UTC  CROP  P14 P14_c01.jpg scan_box=486,2093,806,2197 size=700x228
2026-12-02 08:28:36 UTC  CROP  P16 P16_c01.jpg scan_box=54,1994,442,2248 size=700x458 on=G05
2026-12-02 08:29:48 UTC  READINGS  places=13 letters=26 seen_sha256=25d9fdb47509547cabb311ce68ec5f5daad00eeb74b204a63c462a0fbb6ae47b
2026-12-02 08:33:05 UTC  APPLY  places=13 changed=4 page_sha256=bb857f0278400c39ad53002bc921b02a3afd63e309e7aa973431feba852f66d7 answers_sha256=bf9b0a849175e7aba6c8dfedff4af4a5fca400424e19df9d0b494159b5057cff unknown_commands=0
2026-12-02 08:33:05 UTC  DONE  all conditions hold
2026-12-02 08:36:16 UTC  DONE  all conditions hold
```
