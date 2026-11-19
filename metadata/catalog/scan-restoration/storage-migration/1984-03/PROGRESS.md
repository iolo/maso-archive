# 1984-03 article storage migration

Each entry records a checked article conversion and native rebuild.

| TOC | Title | Crops | Retired ZIP members accounted for | Receipt |
| --- | --- | ---: | ---: | --- |
| 0001 | 특집 : 한글 명령 컴퓨터의 설계 | 150 | 1113 | [Article receipt](0001.json) |
| 0003 | 추리력테스트 | 24 | 190 | [Article receipt](0003.json) |
| 0004 | 모래시계 | 18 | 70 | [Article receipt](0004.json) |
| 0005 | 기초 공작실 게임패들의 제작 | 29 | 93 | [Article receipt](0005.json) |
| 0006 | 맛있는 사과가 들어 있어요 | 11 | 42 | [Article receipt](0006.json) |
| 0007 | 올 인원 | 18 | 67 | [Article receipt](0007.json) |
| 0008 | 팽이 놀이 | 11 | 42 | [Article receipt](0008.json) |
| 0009 | 사냥게임 | 45 | 175 | [Article receipt](0009.json) |
| 0010 | 영어 단어 퍼즐 게임 | 13 | 47 | [Article receipt](0010.json) |
| 0011 | 매직 스퀘어 | 12 | 46 | [Article receipt](0011.json) |
| 0012 | 당신도 암산왕 | 14 | 54 | [Article receipt](0012.json) |
| 0013 | 불꽃 놀이 | 7 | 23 | [Article receipt](0013.json) |
| 0015 | 베이직 강좌 | 41 | 150 | [Article receipt](0015.json) |
| 0016 | 소프트웨어 복사 방지 기술 | 42 | 151 | [Article receipt](0016.json) |
| 0017 | 컴퓨터와 수 | 107 | 650 | [Article receipt](0017.json) |
| 0018 | 마이크로 컴퓨터 시스템 입문 | 100 | 684 | [Article receipt](0018.json) |
| 0019 | 자동실행 테이프의 전모 | 73 | 272 | [Article receipt](0019.json) |
| 0020 | 자료 구조 | 43 | 161 | [Article receipt](0020.json) |
| 0021 | 기계어 강좌 | 43 | 155 | [Article receipt](0021.json) |
| 0023 | 심층적 회귀분석 | 166 | 1258 | [Article receipt](0023.json) |
| 0024 | Visicalc의 활용 | 157 | 1085 | [Article receipt](0024.json) |
| 0025 | 서북 편란법 | 58 | 414 | [Article receipt](0025.json) |
| 0026 | 데이터 베이스 패키지 | 31 | 107 | [Article receipt](0026.json) |
| 0027 | 의료보험수가 계산 프로그램 | 108 | 688 | [Article receipt](0027.json) |
| 0028 | UP DATE 프로그램의 작성 | 38 | 135 | [Article receipt](0028.json) |
| 0030 | 기계어 테크닉 | 41 | 156 | [Article receipt](0030.json) |
| 0031 | 컴퓨터의 마담 뚜 인터페이스 | 71 | 506 | [Article receipt](0031.json) |
| 0032 | 도형정의표의 정복 | 105 | 718 | [Article receipt](0032.json) |
| 0033 | A/D, D/A의 이론과 실제 | 165 | 1161 | [Article receipt](0033.json) |
| 0035 | 한글 워드 프로세서 프로그램 | 43 | 286 | [Article receipt](0035.json) |
| 0036 | 터널 통과 게임 | 18 | 58 | [Article receipt](0036.json) |
| 0037 | 심층취재 : 살아서 움직이는 현장 세운상가 | 71 | 249 | [Article receipt](0037.json) |
| 0039 | 편집자 노트 | 9 | 37 | [Article receipt](0039.json) |
| 0040 | 정보 레이다 | 97 | 359 | [Article receipt](0040.json) |
| 0041 | 디버깅 룸 | 19 | 65 | [Article receipt](0041.json) |
| 0042 | Q&A | 56 | 213 | [Article receipt](0042.json) |
| 0043 | 광고색인 | 5 | 15 | [Article receipt](0043.json) |
| 0044 | 공모결과 발표 | 6 | 25 | [Article receipt](0044.json) |

The assembled 1984-03 native volume passed the standalone checker with all 38 migrated articles, six headings, four covers and 30 other scans. See the [volume build receipt](volume.json). The archive-wide media audit below records the retirement of historical variants.

A second rebuild of all 38 articles reproduced the native manifests in a fresh directory with access to the historical packages and caches blocked. See the [independent rebuild receipt](independent.json).

The [package cutover](package-cutover.json) moved 8,139 image and ZIP paths to a recoverable rollback under work. Superseded package metadata is archived under `evidence/storage-migration/historical/`. The active packages and volume reference contain zero rasters or ZIPs. Subsequent passes converted the historical review images under restoration.

The [archive-wide audit](media-cutover.json) verified all 273 original scans. It records 24,863 retired historical image and ZIP paths and zero image paths awaiting conversion. The [OCR continuity receipt](ocr-continuity.json) identifies an archived source for every distinct member of the retired OCR ZIPs.

The subsequent [independent replay](annotated-sample-replay.json) regenerated a dump comparison with its original pinned caption font, an annotated listing band, a full-page news review, a worksheet rule comparison and the information-group heading from the archive. At that checkpoint, the remaining 395 paths held 391 distinct historical views. Two more passes retired 152 paths, including heading frames, comparison boards and flow diagrams. The public restore command reproduced the page 106 assembler diagram with its original outlined arrowheads. At that checkpoint, 243 paths held 239 distinct views. Another 73 views reproduced from recorded geometry, including the original misplaced annotations in the Radar trial, individual scatter-plot marks and code columns. That audit listed 170 remaining paths and 166 distinct views. The next 36 retired paths included the masked OCR pages for folios 147, 164 and 219, geometry for a sideways figure, and the two early number-system figure sheets. Each of the 134 paths remaining at that point had a distinct image. A further 38 paths were retired after recovering the original cover previews, listing rows enlarged for review, circuit panels and the rotated inscription. The [independent replay](mask-and-detail-replay.json) reproduced seven historical outputs with access to the former rasters, donors and work cache blocked. That audit listed 96 remaining historical paths. The next 27 included the original trial annotations for the Magic screen and medical forms, VisiCalc counting guides and the source comparison at the Northwest program listing boundary. The [comparison replay](comparison-review-replay.json) verified five outputs independently. That audit listed 69 remaining historical paths. Another 37 paths reproduced, including five page-map comparisons, four photographed letter-grid first readings, original and revised keyboard-control boxes, program legends and targeted source details. That audit listed 32 remaining historical paths. The next 16 included both historical component-table overlays, the 512-position glyph sheet, corrections to listing boundaries and caption boards. The [glyph review replay](glyph-review-replay.json) checked five outputs. That audit listed 16 remaining historical paths.


The [final independent replay](final-review-replay.json) reproduced all 16 from
the canonical scans and archived recipes with donor files, earlier images and
the existing work cache inaccessible. Examples include the annotated hunting
flowchart, the operator and replacement-row examples, the three medical diagram
margins and the original numbered command-table rows. Every output matched its
historical SHA-256. The [OCR continuity audit](ocr-continuity.json) accounted
for all 13,308 distinct historical ZIP members. The standalone volume checker
passed again after the last retirement. The local rollback is available under
`work/scan-restoration/1984-03-migration/legacy-rollback/`.
