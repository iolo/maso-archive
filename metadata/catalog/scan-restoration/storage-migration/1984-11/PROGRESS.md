# 1984-11 article storage migration

Each entry records a checked article conversion and native rebuild.

| TOC | Title | Crops | Retired ZIP members accounted for | Receipt |
| --- | --- | ---: | ---: | --- |
| 0001 | 특집I : 애플베이직에서 기계어로 | 169 | 1220 | [Article receipt](0001.json) |
| 0032 | 읽을거리 : 통합 소프트웨어 | 69 | 538 | [Article receipt](0032.json) |
| 0034 | 편집자 노트 | 6 | 22 | [Article receipt](0034.json) |
| 0002 | 특집II : 기계어로 음악구현 | 102 | 800 | [Article receipt](0002.json) |
| 0004 | 개구리 | 18 | 70 | [Article receipt](0004.json) |
| 0005 | 3차원 우주전쟁 | 16 | 62 | [Article receipt](0005.json) |
| 0006 | 미로II | 16 | 62 | [Article receipt](0006.json) |
| 0007 | 아기펭귄 | 38 | 290 | [Article receipt](0007.json) |
| 0008 | 컨닝 | 18 | 67 | [Article receipt](0008.json) |
| 0009 | 배고픈 거미 | 14 | 51 | [Article receipt](0009.json) |
| 0010 | 로즈런너 | 32 | 242 | [Article receipt](0010.json) |
| 0011 | 깡통이 통-통-통 | 24 | 64 | [Article receipt](0011.json) |
| 0013 | 수학을 통한 논리학습 | 52 | 203 | [Article receipt](0013.json) |
| 0014 | 비트 패턴 | 14 | 54 | [Article receipt](0014.json) |
| 0015 | 애플 포트란 | 57 | 223 | [Article receipt](0015.json) |
| 0016 | 기초 테크닉 코너 | 28 | 110 | [Article receipt](0016.json) |
| 0018 | 리스즈트 | 101 | 793 | [Article receipt](0018.json) |
| 0019 | 전산개발 시스템 연구 | 60 | 199 | [Article receipt](0019.json) |
| 0020 | 의료보험 수가계산 | 26 | 200 | [Article receipt](0020.json) |
| 0021 | 어음 거래 관리 | 34 | 134 | [Article receipt](0021.json) |
| 0022 | ISAM | 46 | 170 | [Article receipt](0022.json) |
| 0023 | 비지캘크 한계의 극복 | 63 | 205 | [Article receipt](0023.json) |
| 0024 | 텍스트 화일이란? | 115 | 870 | [Article receipt](0024.json) |
| 0026 | 애플 EPROM 프로그래머의 제작 | 68 | 508 | [Article receipt](0026.json) |
| 0027 | MAX-PRINT | 21 | 79 | [Article receipt](0027.json) |
| 0029 | 공모총평 | 10 | 38 | [Article receipt](0029.json) |
| 0030 | SPC-CLOCK | 42 | 160 | [Article receipt](0030.json) |
| 0031 | 사운드 키보드 | 31 | 116 | [Article receipt](0031.json) |
| 0035 | 정보 레이다 | 152 | 1176 | [Article receipt](0035.json) |
| 0036 | 메아리 | 30 | 115 | [Article receipt](0036.json) |
| 0037 | 디버깅 룸 | 18 | 70 | [Article receipt](0037.json) |
| 0038 | 복덕방 | 15 | 55 | [Article receipt](0038.json) |
| 0039 | Q&A | 32 | 117 | [Article receipt](0039.json) |
| 0040 | 광고색인 | 4 | 14 | [Article receipt](0040.json) |

The assembled 1984-11 native volume passed the standalone checker with all 34 migrated articles, six headings, four covers and 37 other scans. See the [volume build receipt](volume.json). Historical variant retirement is tracked separately.

A second rebuild of all 34 articles reproduced the native manifests in a fresh directory with access to the historical packages and caches blocked. See the [independent rebuild receipt](independent.json).

The [package cutover](package-cutover.json) moved 5,213 image and ZIP paths to a recoverable rollback under work. Superseded package metadata is archived under `evidence/storage-migration/historical/`. The active packages and volume reference contain zero rasters or ZIPs. Later passes converted the historical review images under restoration.

The [archive-wide audit](media-cutover.json) verified all 246 original scans. It records 13,101 retired historical paths and zero historical image or ZIP paths awaiting conversion. The archive also retains 19 original volunteer-review browser captures. The [OCR continuity receipt](ocr-continuity.json) identifies an archived source for every distinct member of the retired OCR ZIPs.

The **November 1984 volume storage migration is complete**. The [last 21 review images](final-review-replay.json) reproduced their historical checksums in isolation using the archived scans. These include original and corrected boundary guides and composite comparison sheets. The 34 restored article packages retain their recorded readings and review outcomes.
