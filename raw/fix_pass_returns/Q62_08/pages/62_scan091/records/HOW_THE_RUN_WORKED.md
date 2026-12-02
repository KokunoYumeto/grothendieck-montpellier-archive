# How the run worked: Q62_08_62_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_08_62_091

Page: cote 62, scan 91. Written by tools/done.py from out/progress.log, 2026-12-02 13:31:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:34 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-02 13:00:41 UTC  CROP  P01 P01_c01.jpg scan_box=574,79,816,183 size=700x301
2026-12-02 13:00:41 UTC  CROP  P04 P04_c01.jpg scan_box=676,405,1064,509 size=700x188
2026-12-02 13:00:41 UTC  CROP  P04 P04_c02.jpg scan_box=1474,411,1664,580 size=700x623
2026-12-02 13:00:41 UTC  CROP  P06 P06_c01.jpg scan_box=586,681,828,827 size=700x422
2026-12-02 13:00:42 UTC  CROP  P06 P06_c02.jpg scan_box=1048,693,1385,846 size=700x318
2026-12-02 13:00:42 UTC  CROP  P07 P07_c01.jpg scan_box=509,932,812,1034 size=700x236
2026-12-02 13:00:42 UTC  CROP  P07 P07_c02.jpg scan_box=810,904,1154,1063 size=700x324
2026-12-02 13:00:42 UTC  CROP  P10 P10_c01.jpg scan_box=1035,1058,1251,1163 size=700x340
2026-12-02 13:00:43 UTC  CROP  P11 P11_c01.jpg scan_box=597,1171,1049,1260 size=700x138
2026-12-02 13:00:43 UTC  CROP  P12 P12_c01.jpg scan_box=589,1272,765,1347 size=700x298
2026-12-02 13:00:43 UTC  CROP  P14 P14_c01.jpg scan_box=586,1336,1039,1534 size=700x306
2026-12-02 13:00:43 UTC  CROP  P14 P14_c02.jpg scan_box=742,1544,1049,1651 size=700x244
2026-12-02 13:00:44 UTC  CROP  P15 P15_c01.jpg scan_box=1320,1463,1659,1571 size=700x223
2026-12-02 13:00:44 UTC  CROP  P16 P16_c01.jpg scan_box=641,1578,982,1664 size=700x177
2026-12-02 13:00:44 UTC  CROP  P17 P17_c01.jpg scan_box=897,1606,1228,1671 size=700x137
2026-12-02 13:00:44 UTC  CROP  P18 P18_c01.jpg scan_box=665,1659,846,1746 size=700x336
2026-12-02 13:00:45 UTC  CROP  P21 P21_c01.jpg scan_box=700,1884,908,1962 size=700x262
2026-12-02 13:00:45 UTC  CROP  P22 P22_c01.jpg scan_box=965,1886,1197,1957 size=700x214
2026-12-02 13:00:45 UTC  CROP  P23 P23_c01.jpg scan_box=57,2072,189,2165 size=700x493 on=page.jpg
2026-12-02 13:01:43 UTC  CROP  P02 P02_c01.jpg scan_box=609,204,795,284 size=700x301
2026-12-02 13:01:43 UTC  CROP  P13 P13_c01.jpg scan_box=1261,1258,1570,1357 size=700x224
2026-12-02 13:01:44 UTC  CROP  P06 P06_c03.jpg scan_box=507,830,698,904 size=700x271
2026-12-02 13:01:44 UTC  CROP  P07 P07_c03.jpg scan_box=731,946,881,1039 size=700x434
2026-12-02 13:02:29 UTC  READINGS  places=16 letters=27 seen_sha256=0939257110a3d41683c94864164c22537b8bfe4d25179e3daf52c12fafd816df
2026-12-02 13:06:04 UTC  APPLY  places=16 changed=12 page_sha256=f92beecf1c2574361b9769995f63a36cc7a05cf2a2bffe5a9efbe6fd90448010 answers_sha256=a586c27ca12232af33f21bd520d8646f5a106f723fadae470a907e31f6434f4c unknown_commands=0
2026-12-02 13:06:04 UTC  DONE  all conditions hold
2026-12-02 13:31:39 UTC  DONE  all conditions hold
```
