# How the run worked: Q80_07_80_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_07_80_045

Page: cote 80, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:27 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=27
2026-12-02 09:28:15 UTC  CROP  P01 P01_c01.jpg scan_box=1230,56,1504,140 size=700x215
2026-12-02 09:28:16 UTC  CROP  P01 P01_c02.jpg scan_box=815,135,1027,205 size=700x231
2026-12-02 09:28:16 UTC  CROP  P02 P02_c01.jpg scan_box=698,233,937,344 size=700x325
2026-12-02 09:28:16 UTC  CROP  P03 P03_c01.jpg scan_box=296,362,554,449 size=700x236
2026-12-02 09:28:17 UTC  CROP  P03 P03_c02.jpg scan_box=1270,342,1589,435 size=700x204
2026-12-02 09:28:17 UTC  CROP  P05 P05_c01.jpg scan_box=1122,521,1288,610 size=700x375
2026-12-02 09:28:18 UTC  CROP  P06 P06_c01.jpg scan_box=1402,622,1665,699 size=700x205
2026-12-02 09:28:18 UTC  CROP  P07 P07_c01.jpg scan_box=992,699,1076,766 size=700x558
2026-12-02 09:28:18 UTC  CROP  P09 P09_c01.jpg scan_box=915,827,993,912 size=642x700
2026-12-02 09:28:19 UTC  CROP  P10 P10_c01.jpg scan_box=1100,832,1209,926 size=700x604
2026-12-02 09:28:19 UTC  CROP  P12 P12_c01.jpg scan_box=1419,876,1517,970 size=700x671
2026-12-02 09:28:20 UTC  CROP  P13 P13_c01.jpg scan_box=1248,1005,1480,1122 size=700x353
2026-12-02 09:28:20 UTC  CROP  P13 P13_c02.jpg scan_box=218,658,590,855 size=700x371
2026-12-02 09:28:20 UTC  CROP  P16 P16_c01.jpg scan_box=1422,1148,1662,1233 size=700x248
2026-12-02 09:28:21 UTC  CROP  P17 P17_c01.jpg scan_box=636,1374,1002,1460 size=700x164
2026-12-02 09:28:21 UTC  CROP  P20 P20_c01.jpg scan_box=1430,1530,1572,1609 size=700x389
2026-12-02 09:28:22 UTC  CROP  P21 P21_c01.jpg scan_box=981,1646,1186,1740 size=700x321
2026-12-02 09:28:22 UTC  CROP  P22 P22_c01.jpg scan_box=1052,1579,1511,1675 size=700x146
2026-12-02 09:28:23 UTC  CROP  P23 P23_c01.jpg scan_box=646,1772,1105,1866 size=700x143
2026-12-02 09:28:23 UTC  CROP  P24 P24_c01.jpg scan_box=518,1829,999,1978 size=700x217
2026-12-02 09:28:23 UTC  CROP  P24 P24_c02.jpg scan_box=1171,1796,1541,1957 size=700x305
2026-12-02 09:28:24 UTC  CROP  P25 P25_c01.jpg scan_box=1158,1934,1661,2052 size=700x164
2026-12-02 09:28:24 UTC  CROP  P26 P26_c01.jpg scan_box=1225,2034,1627,2138 size=700x181
2026-12-02 09:28:25 UTC  CROP  P27 P27_c01.jpg scan_box=237,2243,659,2313 size=700x116
2026-12-02 09:29:57 UTC  CROP  P22 P22_c02.jpg scan_box=1283,1581,1419,1656 size=700x386
2026-12-02 09:29:58 UTC  CROP  P01 P01_c03.jpg scan_box=1241,141,1478,224 size=700x245
2026-12-02 09:30:50 UTC  READINGS  places=20 letters=39 seen_sha256=c055bd32b48bc7e43d810ef06dc9fb7852cc6ba12c07c87f9f23ec4d48a2efc2
2026-12-02 09:34:34 UTC  APPLY  places=20 changed=3 page_sha256=741c4829331653a4558751bc6b44b2d78384bf106fec413ececd89a6221df982 answers_sha256=cbaeb83a8765d755f3a4617d5bf1f896081af1c184d37d9a07c3be934121bad7 unknown_commands=0
2026-12-02 09:34:35 UTC  DONE  all conditions hold
2026-12-02 09:47:30 UTC  DONE  all conditions hold
```
