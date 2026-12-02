# How the run worked: Q117_01_117_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_01_117_018

Page: cote 117, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:11:40 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=12
2026-12-02 13:13:12 UTC  CROP  P01 P01_c01.jpg scan_box=520,68,611,151 size=700x638
2026-12-02 13:13:13 UTC  CROP  P02 P02_c01.jpg scan_box=884,87,976,154 size=700x510
2026-12-02 13:13:13 UTC  CROP  P03 P03_c01.jpg scan_box=446,789,800,905 size=700x229
2026-12-02 13:13:13 UTC  CROP  P03 P03_c02.jpg scan_box=1063,875,1686,998 size=700x138
2026-12-02 13:13:13 UTC  CROP  P04 P04_c01.jpg scan_box=884,1102,1070,1425 size=403x700
2026-12-02 13:13:13 UTC  CROP  P04 P04_c02.jpg scan_box=507,1192,875,1303 size=700x211
2026-12-02 13:13:13 UTC  CROP  P05 P05_c01.jpg scan_box=427,1433,707,1565 size=700x330
2026-12-02 13:13:14 UTC  CROP  P06 P06_c01.jpg scan_box=801,1556,913,1651 size=700x594
2026-12-02 13:13:14 UTC  CROP  P07 P07_c01.jpg scan_box=1355,1556,1538,1634 size=700x298
2026-12-02 13:13:14 UTC  CROP  P09 P09_c01.jpg scan_box=1323,1640,1531,1738 size=700x330
2026-12-02 13:13:14 UTC  CROP  P10 P10_c01.jpg scan_box=518,1749,683,1972 size=518x700
2026-12-02 13:13:14 UTC  CROP  P10 P10_c02.jpg scan_box=688,1754,968,1870 size=700x290
2026-12-02 13:13:15 UTC  CROP  P11 P11_c01.jpg scan_box=463,1848,1189,1921 size=700x70
2026-12-02 13:13:15 UTC  CROP  P12 P12_c01.jpg scan_box=698,2067,849,2151 size=700x389
2026-12-02 13:14:40 UTC  CROP  P10 P10_c03.jpg scan_box=581,1875,671,1968 size=677x700
2026-12-02 13:15:31 UTC  READINGS  places=11 letters=22 seen_sha256=d482b593c6694c346113541f7b3b039e713fc75d05104008f6b32bceae9ff64e
2026-12-02 13:19:22 UTC  APPLY  places=11 changed=5 page_sha256=0c6aeba2bdafe4cd044ce434beec5f3b63bc1be3da8ea75c5d004edf8f4153f9 answers_sha256=4280f26fb5ea70e63752fc76a42d51d5fcc3827daa905f94c8b488c3c238a5bd unknown_commands=0
2026-12-02 13:19:22 UTC  DONE  all conditions hold
2026-12-02 13:27:30 UTC  APPLY  places=11 changed=5 page_sha256=0c6aeba2bdafe4cd044ce434beec5f3b63bc1be3da8ea75c5d004edf8f4153f9 answers_sha256=4ac6b522f29aa8cc6900db75952eca3d4e2084d896de85749afe9f42e63d5a52 unknown_commands=0
2026-12-02 13:27:30 UTC  DONE  all conditions hold
2026-12-02 13:28:07 UTC  DONE  all conditions hold
```
