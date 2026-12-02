# How the run worked: Q135_07_135_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_07_135_045

Page: cote 135, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 10 |
| SENSE | 6 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:46 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=24
2026-12-02 11:59:30 UTC  CROP  P01 P01_c01.jpg scan_box=1198,266,1269,325 size=700x582
2026-12-02 11:59:30 UTC  CROP  P11 P11_c01.jpg scan_box=1531,817,1629,865 size=700x343
2026-12-02 11:59:30 UTC  CROP  P12 P12_c01.jpg scan_box=1138,898,1306,978 size=700x333
2026-12-02 11:59:30 UTC  CROP  P19 P19_c01.jpg scan_box=256,1354,307,1407 size=674x700
2026-12-02 11:59:31 UTC  CROP  P02 P02_c01.jpg scan_box=1394,314,1607,370 size=700x184
2026-12-02 11:59:31 UTC  CROP  P03 P03_c01.jpg scan_box=959,374,1028,425 size=700x517
2026-12-02 11:59:31 UTC  CROP  P04 P04_c01.jpg scan_box=1324,425,1424,481 size=700x392
2026-12-02 11:59:31 UTC  CROP  P05 P05_c01.jpg scan_box=1477,468,1640,532 size=700x275
2026-12-02 11:59:31 UTC  CROP  P06 P06_c01.jpg scan_box=1022,637,1147,699 size=700x347
2026-12-02 11:59:31 UTC  CROP  P08 P08_c01.jpg scan_box=1455,622,1632,693 size=700x281
2026-12-02 11:59:32 UTC  CROP  P09 P09_c01.jpg scan_box=481,805,715,883 size=700x233
2026-12-02 11:59:32 UTC  CROP  P10 P10_c01.jpg scan_box=760,824,910,876 size=700x243
2026-12-02 11:59:32 UTC  CROP  P13 P13_c01.jpg scan_box=1250,973,1342,1024 size=700x388
2026-12-02 11:59:32 UTC  CROP  P14 P14_c01.jpg scan_box=1074,1021,1189,1084 size=700x383
2026-12-02 11:59:32 UTC  CROP  P16 P16_c01.jpg scan_box=574,1232,745,1301 size=700x282
2026-12-02 11:59:32 UTC  CROP  P17 P17_c01.jpg scan_box=867,1250,924,1298 size=700x589
2026-12-02 11:59:33 UTC  CROP  P18 P18_c01.jpg scan_box=1439,1297,1522,1349 size=700x439
2026-12-02 11:59:33 UTC  CROP  P21 P21_c01.jpg scan_box=1081,1509,1202,1566 size=700x330
2026-12-02 11:59:33 UTC  CROP  P22 P22_c01.jpg scan_box=1557,1555,1677,1614 size=700x344
2026-12-02 12:01:03 UTC  CROP  P01 P01_c02.jpg scan_box=1040,160,1241,220 size=700x209 on=page.jpg
2026-12-02 12:02:00 UTC  READINGS  places=21 letters=42 seen_sha256=3f76cff1ec8d20858e8acfa0cd3cad1d7a378aa1b18e8e14ec08a336ade0b5f9
2026-12-02 12:03:55 UTC  CROP  X01 X01_c01.jpg scan_box=1097,539,1228,591 size=700x278 on=G01
2026-12-02 12:03:55 UTC  CROP  X02 X02_c01.jpg scan_box=988,1091,1068,1140 size=700x429 on=G04
2026-12-02 12:03:55 UTC  CROP  X03 X03_c01.jpg scan_box=529,1244,614,1298 size=700x445 on=G05
2026-12-02 12:06:02 UTC  APPLY  places=21 changed=14 page_sha256=2d16a0ccf9139bf71922d5c7f2dd5fd2642184c23fdafc30a1c0a46b76b5dbb8 answers_sha256=fad4383220fac8be9bc7248a7566d2ab9f59206e037c4687817dd9790f024c7f unknown_commands=0
2026-12-02 12:06:03 UTC  DONE  all conditions hold
2026-12-02 12:14:20 UTC  APPLY  places=21 changed=14 page_sha256=45124e2b0de8dd662ef3732192049461a926417906a0fed8d75a0751403a019d answers_sha256=a60e78ebfb41e467394be71668678a199a69735eed2a85539b7135ee382b03e9 unknown_commands=0
2026-12-02 12:14:21 UTC  DONE  all conditions hold
2026-12-02 12:15:20 UTC  DONE  all conditions hold
```
