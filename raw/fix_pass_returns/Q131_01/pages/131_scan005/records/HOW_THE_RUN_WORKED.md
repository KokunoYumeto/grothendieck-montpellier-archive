# How the run worked: Q131_01_131_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_01_131_005

Page: cote 131, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:29 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=32
2026-12-02 08:29:40 UTC  CROP  P01 P01_c01.jpg scan_box=280,28,372,127 size=651x700
2026-12-02 08:29:40 UTC  CROP  P02 P02_c01.jpg scan_box=993,12,1098,137 size=588x700
2026-12-02 08:29:40 UTC  CROP  P06 P06_c01.jpg scan_box=1358,210,1648,290 size=700x193
2026-12-02 08:29:40 UTC  CROP  P07 P07_c01.jpg scan_box=918,317,1193,403 size=700x219
2026-12-02 08:29:41 UTC  CROP  P10 P10_c01.jpg scan_box=341,610,633,676 size=700x158
2026-12-02 08:29:41 UTC  CROP  P11 P11_c01.jpg scan_box=812,669,884,759 size=560x700
2026-12-02 08:29:41 UTC  CROP  P12 P12_c01.jpg scan_box=974,663,1202,744 size=700x249
2026-12-02 08:29:41 UTC  CROP  P13 P13_c01.jpg scan_box=662,757,745,840 size=700x700
2026-12-02 08:29:41 UTC  CROP  P14 P14_c01.jpg scan_box=792,723,1279,827 size=700x149
2026-12-02 08:29:41 UTC  CROP  P15 P15_c01.jpg scan_box=1583,777,1667,858 size=700x675
2026-12-02 08:29:42 UTC  CROP  P17 P17_c01.jpg scan_box=1128,975,1220,1076 size=638x700
2026-12-02 08:29:42 UTC  CROP  P18 P18_c01.jpg scan_box=1228,936,1362,1045 size=700x569
2026-12-02 08:29:42 UTC  CROP  P19 P19_c01.jpg scan_box=624,1106,694,1191 size=576x700
2026-12-02 08:29:42 UTC  CROP  P20 P20_c01.jpg scan_box=763,1095,872,1187 size=700x591
2026-12-02 08:29:42 UTC  CROP  P21 P21_c01.jpg scan_box=549,1226,823,1304 size=700x199
2026-12-02 08:30:23 UTC  CROP  P24 P24_c01.jpg scan_box=876,1257,1045,1388 size=700x543
2026-12-02 08:30:23 UTC  CROP  P25 P25_c01.jpg scan_box=631,1419,713,1482 size=700x538
2026-12-02 08:30:23 UTC  CROP  P26 P26_c01.jpg scan_box=1154,1522,1403,1590 size=700x191
2026-12-02 08:30:24 UTC  CROP  P27 P27_c01.jpg scan_box=403,1726,642,1817 size=700x267
2026-12-02 08:30:24 UTC  CROP  P28 P28_c01.jpg scan_box=658,1651,1178,1798 size=700x198
2026-12-02 08:30:24 UTC  CROP  P29 P29_c01.jpg scan_box=1253,1699,1351,1775 size=700x543
2026-12-02 08:30:24 UTC  CROP  P32 P32_c01.jpg scan_box=1496,1961,1647,2030 size=700x320
2026-12-02 08:30:24 UTC  CROP  P33 P33_c01.jpg scan_box=15,249,268,428 size=700x495 on=G01
2026-12-02 08:30:25 UTC  CROP  P34 P34_c01.jpg scan_box=56,668,376,981 size=700x685 on=G02
2026-12-02 08:31:31 UTC  READINGS  places=24 letters=47 seen_sha256=3a5ba2c35c01ee6ca111e8ae92be65d781053d8309bb24fdf15689eff206b970
2026-12-02 08:33:03 UTC  CROP  X01 X01_c01.jpg scan_box=484,823,603,895 size=700x424 on=G02
2026-12-02 08:34:18 UTC  APPLY  places=24 changed=8 page_sha256=cb5f64913051f63a394657b74845d6506d75f4244d334ae392bc08f9e0e24332 answers_sha256=d6dc2415f3c9d1ea02908ae797c82cbfb4010566d86c9a7320b30a9f6427a963 unknown_commands=0
2026-12-02 08:34:18 UTC  DONE  all conditions hold
2026-12-02 09:00:19 UTC  APPLY  places=24 changed=8 page_sha256=2f2e1b1e46229913f82823078347b90d49e1587456bdb179bf959a15f0616ac8 answers_sha256=a635dad2a98ef500304aafdecd985b8d982e01fed92e900739e0a6afb85df2e2 unknown_commands=0
2026-12-02 09:00:19 UTC  DONE  all conditions hold
2026-12-02 09:05:01 UTC  DONE  all conditions hold
```
