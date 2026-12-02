# How the run worked: Q67_14_67_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_14_67_077

Page: cote 67, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:31 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=13
2026-12-02 11:44:17 UTC  CROP  P01 P01_c01.jpg scan_box=497,109,848,215 size=700x211
2026-12-02 11:44:17 UTC  CROP  P01 P01_c02.jpg scan_box=739,381,928,484 size=700x381
2026-12-02 11:44:17 UTC  CROP  P02 P02_c01.jpg scan_box=223,850,483,982 size=700x355
2026-12-02 11:44:18 UTC  CROP  P04 P04_c01.jpg scan_box=206,991,545,1104 size=700x233
2026-12-02 11:44:18 UTC  CROP  P05 P05_c01.jpg scan_box=365,1140,605,1283 size=700x417
2026-12-02 11:44:18 UTC  CROP  P06 P06_c01.jpg scan_box=1109,1064,1514,1227 size=700x282
2026-12-02 11:44:18 UTC  CROP  P07 P07_c01.jpg scan_box=533,1297,1215,1426 size=700x132
2026-12-02 11:44:18 UTC  CROP  P07 P07_c02.jpg scan_box=763,1590,961,1686 size=700x339
2026-12-02 11:44:18 UTC  CROP  P08 P08_c01.jpg scan_box=1271,1671,1402,1742 size=700x379
2026-12-02 11:44:19 UTC  CROP  P09 P09_c01.jpg scan_box=710,1786,964,1913 size=700x350
2026-12-02 11:44:19 UTC  CROP  P10 P10_c01.jpg scan_box=1322,1847,1532,1961 size=700x380
2026-12-02 11:44:19 UTC  CROP  P11 P11_c01.jpg scan_box=1257,1992,1586,2102 size=700x234
2026-12-02 11:44:19 UTC  CROP  P12 P12_c01.jpg scan_box=158,2124,601,2241 size=700x185
2026-12-02 11:44:19 UTC  CROP  P12 P12_c02.jpg scan_box=688,2125,867,2226 size=700x395
2026-12-02 11:45:09 UTC  READINGS  places=11 letters=21 seen_sha256=b13e5bd1fd20f9c493e7721d21376b5c91ecff929524c32d8893491b8445eeb7
2026-12-02 11:45:55 UTC  CROP  X01 X01_c01.jpg scan_box=153,2125,654,2245 size=700x168 on=G03
2026-12-02 11:46:54 UTC  APPLY  places=11 changed=6 page_sha256=c0cda4a621a1a342ab17f52f70367005634bb6ac0329f50db42f1c7d9d2c9cda answers_sha256=31f53bab3cf0f45c1f67a197197a8bd7aa9f8929876fe9ca3a08b57711106713 unknown_commands=0
2026-12-02 11:46:54 UTC  DONE  all conditions hold
2026-12-02 12:17:02 UTC  DONE  all conditions hold
```
