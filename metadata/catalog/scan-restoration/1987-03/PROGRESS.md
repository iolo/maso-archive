# March 1987 scan restoration

## Source inventory and postcard gap

Verified all 240 numbered scan checksums and the four cover faces against the cleanup inventory. The numbered sequence runs from 1 through 242, with 207 and 208 absent. The [inventory receipt](inventory.json) identifies both matching donor notes about the damaged postcard and the 44 catalog entries. The contents on page 9 list the reader survey on page 207.

## Four cover faces

Restored the contest cover and the SKC, Hyosung and Samsung advertisements. The February and March magazines carry different cover advertisements. The March records identify the disk formats, the two Hyosung models and the SPC-1500 price. Each selected label has coordinates on its original scan. Two independent [cover builds](covers.json) matched across all eleven files.

## Printed contents and page ownership

Checked all 44 [catalog entries against page 9](contents-page.json). Thirty-three have identifiable body scans, ten are [section headings](headings.json), and the reader survey survives through its title and folio alone. The contest opener on page 16 has its own illustrated page. The [source survey](source-location-survey.json) accounts for each of the 240 numbered scans, including the advertisement between contest entries on page 27, the two articles sharing page 139 and the subscription mailer on pages 241–242.

## 특집 : 제3회 1라인 콘테스트 수상작 발표 : 1라인 콘테스트 수상작 발표, page 16

Read the illustrated opening, including the eleven printed folios and all four machine groups. The [article receipt](0001.json) records a match across 18 files in two independent exports.

## 애독자 설문지 모집, missing pages 207–208

The partial package preserves the printed title and folio on page 9. Both donor notes identify the missing postcard. Its questions and layout remain unavailable. The [article receipt](0027.json) records a match across 12 files in two independent exports.

## 심사평, pages 17–18

Restored the judging account, all 32 prize-table entries and the separate special award. Each of the four tables retains its machine, entrant, program and prize. The [article receipt](0002.json) records a match across 72 files in two independent exports.

## 응모자 명단, pages 19–21

Transcribed the entrant, title and category on all 418 printed rows. The four machine totals match the printed introduction, including repeated entries. The Brother advertisement on page 21 is mapped separately. The [article receipt](0003.json) records a match across 80 files in two independent exports.

## 애독자 설문자 당첨자 발표, pages 70–71

Restored the reader prize announcement, the prize tables and their sponsors, and the March collection and mailing dates. The printed introduction announces 100 winners. The [article receipt](0006.json) records a match across 108 files in two independent exports.

## Ranked contest entry 1 of 12, 램 디스크, pages 24–26

Restored Kim Jeong-hwan’s IQ-1000 RAM disk entry, including its memory diagram, operating instructions and assembly annotations. The [entry receipt](0004-01-ram-disk.json) records 150 numbered assembly lines and 256 dump bytes. Each of the 32 eight-byte sums agrees with print. The opening screen preserves the MSX-specific glyphs as a figure.

## Ranked contest entry 2 of 12, SUPER SORT, pages 28–29

Restored Sim Jae-ho’s IQ-1000 sorting program, BASIC demonstration and 106-line assembly listing. The [byte comparison](0004-02-super-sort.json) found one discrepancy in 95 bytes. Line 1960 prints POP HL (E1), while the one-line loader carries C1 (POP BC). The transcription preserves both readings.

## Ranked contest entry 3 of 12, 한글 모듈, pages 30–31

Restored Song Dae-yong’s MSX adapter for printing Hangul with an Apple-compatible printer, including the printed output and its BASIC demonstration. All 28 dump checksums match. Decoding the printed loader’s 120-byte string reproduces every byte of the 33-entry Hangul translation table in the assembly listing. [Entry verification](0004-03-hangul-module.json)

## Ranked contest entry 4 of 12, 뱅크 도스, pages 32–33

Restored Park Mun-seo’s DOS 3.3 bank selector, both catalog displays, the directory diagram and all 40 source lines. All 37 object bytes in the three code segments match the BASIC loader. Two patch addresses in the source comments differ from the loader. The [entry receipt](0004-04-bank-dos.json) identifies the source for both readings.

## Ranked contest entry 5 of 12, 변수 포인터, pages 34–35

Restored Kim Myeong-jun’s variable pointer, both BASIC examples and No Byeong-yeon’s separate rose-drawing program. All 16 machine-code bytes match the one-line loader. The 185-byte memory display confirms the four addresses returned by the example and the four-character string used by both string variables. [Verification record](0004-05-variable-pointer.json)

## Ranked contest entry 6 of 12, 릴로케이터, pages 36–37

Restored Kim Seong-uk’s relocator, its three-stage monitor example and all 60 source lines. Decoding the 172 characters following REM reproduces all 86 machine-code bytes in the source listing. The worked example changes two addresses and leaves the ROM call at $FDED intact. [Entry verification](0004-06-relocator.json)

## Ranked contest entry 7 of 12, 체커, pages 38–39

Restored Choi Gyeong-sik’s condition checker, its five-line BASIC example and all 56 assembler source lines. The loader pairs its last printed digit with the BASIC line terminator to generate RTS. All 71 executable bytes match the listing. The monitor initializer gives A4 as $D000, while the source comment prints $0000. [Entry verification](0004-07-checker.json)

## Ranked contest entry 8 of 12, 핸드어셈블 사전, pages 40–41

Restored Park Mun-seo’s assembler dictionary, both diagrams, three sets of eight LDA addressing examples and all 35 source lines. The BASIC loader and the pointer diagram agree on $AA71. Two of the 46 object bytes in the assembler listing give the pointer bytes in the opposite order. [Entry verification](0004-08-hand-assembler.json)

## Ranked contest entry 9 of 12, 깔끔한 펑션키, pages 42–43

Restored Han Hui-gu’s function keys, all eight BASIC definitions, the input-buffer diagram and the behavior when a definition is missing. The loader’s 162 characters decode to all 81 bytes in the 53-line assembler listing. [Entry verification](0004-09-function-keys.json)

## Ranked contest entry 10 of 12, 퀵 LOAD & SAVE, pages 44–45

Restored Jang Min-seok’s SPC-1000 cassette utility, its pulse diagram, both timing tables and the annotated Z80 listing. All 61 loader bytes match the assembler output, including the nine values used in each operating mode. [Entry verification](0004-10-quick-load-save.json)

## Ranked contest entry 11 of 12, 개량된 삽입키, pages 46–47

Restored Seong Gyeong-hun’s insert-key utility and his separate DELETE KEY submission. The two diagrams show how changing the continuation flag joins screen rows during insertion. All 69 bytes of the loader match the annotated Z80 listing. [Entry verification](0004-11-insert-key.json)

## Ranked contest entry 12 of 12, 2진수 탄생문, pages 48–49

Restored Kim Yeong-han’s binary input and output functions, all three conversion examples and the BASIC demonstration that prints 정보. The Z80 instructions reproduce all 45 loader bytes. Compared the demonstration’s two DATA columns with the 160 visible cells in the enlarged printed output. [Entry verification](0004-12-binary-functions.json)

## Honorable mention 1 of 20, 더블 페이지 램, page 50

Restored Cha Jae-chun’s double-page RAM program and all three worked examples. The loader asks for 80 bytes, but the printed hexadecimal string contains 79 byte pairs. The [entry receipt](0005-01-double-page-ram.json) records the discrepancy for review.

## 각 기종별 1,2,3등 수상작, pages 24–26 and 28–49

Restored all twelve ranked submissions across four machine categories. The article uses 205 source regions on 25 pages. Checked the combined reading against every individual entry and the listing download against the assembled code. Page 27 contains advertisements. The [article receipt](0004.json) records a match across 781 files in two independent exports.

## Honorable mention 2 of 20, 베이직 명령어의 줄임꼴, page 51

Restored Hwang Seong-gyu’s BASIC abbreviations, all nine examples and the 45-line annotated source. The loader and the source agree on 87 of 88 bytes. The loader’s first loop jumps to $F303, three bytes past the printed LOOP1 label. [Entry verification](0005-02-basic-abbreviations.json)

## Honorable mention 3 of 20, SEARCH, page 52

Restored Lee Won-seok’s MSX listing search and its 232-byte dump. All 29 row checksums agree with print. The dump preserves all 144 bytes of the loader’s machine-specific string, and the mapped figure preserves the appearance of its glyphs. [Entry verification](0005-03-search.json)

## Honorable mention 4 of 20, 한글·CAPS, page 53

Restored Kim Seok-gon’s Hangul display-mode switch and both logic tables. All 28 bytes of the BASIC loader match the annotated Z80 source. The final NAND row has an empty input cell in print, which the transcription preserves. [Entry verification](0005-04-hangul-caps.json)

## Honorable mention 5 of 20, 편타, page 54

Restored Kim Cheol-su’s MSX line-recall utility, its 45-line assembly source and all three BIOS descriptions. Two instructions in the printed source name H as the register. Both corresponding opcodes in the 85-byte loader store HL. [Entry verification](0005-05-line-recall.json)

## Contest record corrections, pages 32–33 and 53

Corrected the Bank DOS review note to identify its patch comments as printed, and checked the word 프로그램 in the Hangul CAPS introduction against the enlarged source. Updated both entry receipts.

## Honorable mention 6 of 20, 베이직에서 찾아요, page 55

Restored No Byeong-yeon’s BASIC search, including its literal and token searches, ampersand-vector example and terminal output. The 172 encoded characters in the opening listing match the separate worked example byte for byte. [Entry verification](0005-06-find-in-basic.json)

## Honorable mention 7 of 20, 프로그램 변환기, page 56

Restored Jeon Jeong-hwan’s program converter, including the examples that replace a character or a BASIC token. All 74 bytes decoded from its A–P string match the addressed assembly listing. [Entry verification](0005-07-program-converter.json)

## Honorable mention 8 of 20, 즐거운 에러, page 57

Restored Lee Chan-jin’s DOS and BASIC error handler. All 32 bytes written for the main routine match the disassembly. The printed disassembly also shows a BRK at $0320, immediately after the loader’s final byte. [Entry verification](0005-08-pleasant-error.json)

## Honorable mention 9 of 20, 춤추는 나비, page 58

Restored Park Gyeong-won’s animated butterfly, its illustration and the author’s 21 statement explanations. The 19 shape-table fields match the loader’s memory range. The two offsets confirm that the movement shape shares the end of the butterfly’s data. [Entry verification](0005-09-dancing-butterfly.json)

## Honorable mention 10 of 20, 보석, page 59

Restored Jo Gyeong-u’s jewelry graphics program with its ten-byte shape table, the single and overlapping outline comparison, and the printed output. This finishes the five PC-8000 honorable mentions on pages 55–59. [Entry verification](0005-10-gems.json)

## Honorable mention 11 of 20, 베이직 리스트 체크썸, page 60

Restored Kim Eung-seok’s BASIC listing checksum. All 51 bytes in the main loader match the addressed assembler listing. The inset has a 48-byte version that skips the three rotations and adjusts both branch offsets. Both monitor strings match their printed character counts. [Entry verification](0005-11-basic-checksum.json)

## Honorable mention 12 of 20, TASC용 HELLO, page 61

Restored Seong Chang-gyeong’s loader, the three-line example and the memory map. Its 4,007-byte range ends at $17A9 after relocation. The printed loader uses a comma between addresses where the prose gives a period. Both readings are preserved. [Entry verification](0005-12-tasc-hello.json)

## Honorable mention 13 of 20, 리턴, page 62

Restored Kim Myeong-jun’s state save and restore utility. Checked all 94 addressed bytes and seven relative branches. The prose alternates between Ctrl-Q and Ctrl-A for restoration. The assembly tests $91. The encoded BASIC line retains visible notation for the control characters and required trailing space, with a volunteer review note. [Entry verification](0005-13-return.json)

## Honorable mention 14 of 20, 프로그램 제네레이터, page 63

Restored Lee Yeong-gyun’s program generator, both loaders and three terminal examples. All 22 bytes in the worked DATA conversion match the disk loader. The tape loader requests 83 bytes but prints only 165 encoded characters. Its final 9 has no visible partner. [Entry verification](0005-14-program-generator.json)

## Honorable mention 15 of 20, 파라미터 F, page 64

Restored Park Sang-jun’s DOS 3.3 field parameter and CATALOG changes. The 26-byte routine matches the assembly listing. Two patch addresses differ between the prose and the loader. Both readings are preserved. [Entry verification](0005-15-parameter-f.json)

## Honorable mention 16 of 20, 커서 체커, page 65

Restored Kim Ju-yeop’s cursor checker and its Z80 source. The 60-byte loader covers $FF00–FF3B. Both calls to the decimal conversion routine and all four character-output calls match the printed source. [Entry verification](0005-16-cursor-checker.json)

## Honorable mention 17 of 20, 깔끔한 LABEL, page 66

Restored Im In-geon’s label extension, the 29-byte routine and the two side-by-side examples. All six labels correspond across the examples. The second listing ends its line 1130 string at the printed line boundary. [Entry verification](0005-17-clean-label.json)

## Honorable mention 18 of 20, 3페이지 텍스트, page 67

Restored Park Hwan-gu’s three-page main display and one-page scratch display. Verified the three byte-exchange calls and the four flag and data bytes at the end of the 60-byte loader. [Entry verification](0005-18-three-page-text.json)

## Honorable mention 19 of 20, SPEED, page 68

Restored Kim Yong-ung’s SPD print-speed command, its 0–255 scale, loader and assembly. Checked the count byte, all four relative branches and the two patched entry addresses. [Entry verification](0005-19-speed.json)

## Honorable mention 20 of 20, 텍스트 하드카피, page 69

Restored Jang Seok-won’s text hardcopy utility. All 45 loader bytes match the addressed listing. The two loops print 2,048 characters. The prose prints a conflicting hexadecimal endpoint of 7FFFH. [Entry verification](0005-20-text-hardcopy.json)

## 각 기종별 장려상 수상작, pages 50–69

Restored all 20 honorable mentions, five for each of the four computers. The full article preserves every source region from the individually reviewed entries. The listing download was checked against those entries, including the distinct disk and tape versions and the marked control characters. The [article receipt](0005.json) records a match across 902 files in two independent exports.

## 전산인의 화장실, page 86

Restored the introduction and all 23 humorous glossary entries. The definition for 향상되고 진보된 continues from the foot of the left column to the head of the right. The [article receipt](0026.json) records a match across 112 files in two independent exports.

## 쉬운 베이직(2) : FOR∼NEXT, pages 74–76

Restored the four worked examples, loop diagram and the IBM PC, MSX and Applesoft birthday programs with their annotations. All 52 numbered program lines are present in the listing download. Example 1 retains the printed caption’s count of three and both programs’ count of five. The [article receipt](0008.json) records a match across 307 files in two independent exports.

## 기계어의 세계(6) : 우회전 명령, pages 78–80

Restored the five numbered figures, right-shift diagrams, value table and 6502 worked examples. All 64 values in the table satisfy the printed mask. The review notes preserve the accumulator and zero-flag inconsistencies and the unusual branch destination of figure 3. The [article receipt](0009.json) records a match across 252 files in two independent exports.

## 편집자 노트, page 15

Restored all four paragraphs of the unlisted editor’s note about contest submissions, the reader survey and the balance of 8-bit and 16-bit coverage. The record includes the photograph and Nam Ju-hwan’s printed credit. [Page record](unlisted-015.json)

## 정보시대의 책 · 정보시대의 책들, page 85

Restored the advertisements for 실리콘 밸리의 열풍 and 실무 OA alongside the BIOS lesson. The nine source regions preserve both covers, headings and body copy. The first cover’s smallest type is marked for review. [Page record](unlisted-085.json)

## 기계어로의 초대(7) : BIOS의 사용법, pages 82–85

Restored Jeong Chan-yong’s four BIOS exercises and all four addressed Z80 listings. The object bytes run continuously from $D000 in each listing, across 36, 53, 57 and 51 bytes respectively. The three stored messages decode to the printed seventeen characters. The two book panels on page 85 have a separate source record. The [article receipt](0010.json) records a match across 202 files in two independent exports.

## 과월호가 바닥나고 있습니다., page 96

Restored the back-volume order notice. It points readers to the November 1985 supplement and February 1986 article index. The separate reference to April in the paragraph above belongs to the Turbo Prolog lesson. [Page record](unlisted-096.json)

## 터보 프롤로그(8) : 터보 프롤로그의 특수 기능, pages 88–96

Restored the six sections, six numbered figures, three program panels and the two list-reversal examples. All 154 source regions are bound to the reading. The review notes preserve the differences between the C routine and the prose, punctuation in the editor listing and the conflicting parse-tree reference on page 96. The back-volume order notice has its own record. The [article receipt](0011.json) records a match across 601 files in two independent exports.

## 컴퓨터전문매장 개장 · 청운서림, page 108

Restored the Cheongun bookstore advertisement below the FDT article, including its services, membership card, Daegu street map and opening hours. [Page record](unlisted-108.json)

## 이제 컴퓨터를 모르면 안된대요, 아빠!, page 1

Restored the Daewoo IQ 2000 advertisement, including the CPC-300 price of ₩345,000, the 128 KB and 512-color claims, and the regional dealer directory. [Page record](unlisted-001.json)

## 사무실의 작은 정보기지 · 금성플로피디스크, page 2

Restored GoldStar’s floppy disk advertisement and all seven specification rows, with the printed model names, track counts, densities and capacities. [Page record](unlisted-002.json)

## Technopia · 超의 技術, page 3

Restored GoldStar’s Technopia advertisement, including all twelve screen subjects, the one-megabit ROM caption and the optical-disc research copy. [Page record](unlisted-003.json)

## 교육용 소프트웨어를 빌려드립니다. (1/2), page 4

Restored the first page of the Soft Village spread, including the RABBIT curriculum, software-service terms and disk-drive discount. The headline continues on page 5. [Page record](unlisted-004.json)

## 교육용 소프트웨어를 빌려드립니다. (2/2), page 5

Restored the second page of the Soft Village spread, including RABBIT membership terms, the Yeongdong and Yeouido branch maps, mailing address and opening hours. [Page record](unlisted-005.json)

## 이제 컴퓨터에 관한 일이라면 컴퓨터타운으로 오십시오., page 6

Restored the Yeouido Computer Town advertisement with its departments, training centers, software membership terms, map and hours. [Page record](unlisted-006.json)

## 무엇을 망설이십니까? · CHAMPION-AT, page 7

Restored Harim Electronics’ Champion-AT, Turbo 8800 II, 86XT and FT-5002 advertisement with its prices and retail contacts. [Page record](unlisted-007.json)

## 늑대, 늑대가 온다!, page 8

Restored TriGem’s illustrated shepherd advertisement, including its account of its 1981 exports and the five product lines. [Page record](unlisted-008.json)

## ASM/FORTH(6) : 디버거 KDT, pages 98–108

Restored all eight sections of Sim Gyu-seok’s FDT article. Checked the 231 region bindings, three diagrams, 15 register labels and 13 error entries. The sample byte dump matches the three displayed little-endian words, and the fill and copy examples each cover 17 bytes. The reading notes retain the KDT contents title and the faint final label query. The bookstore advertisement below the closing paragraph has a separate page record. The [article receipt](0012.json) records a match across 918 files in two independent exports.

## 컴퓨터는 꼭 비교해 보시고 선택하십시오. (1/2), page 10

Restored the left half of Soft Village’s comparison, including the six model-specific feature lists, learning software and discount coupon. [Page record](unlisted-010.json)

## 컴퓨터는 꼭 비교해 보시고 선택하십시오. (2/2), page 11

Restored the other six product panels, including the Corona’s printed 20 MB FDD claim, and the two branch maps. [Page record](unlisted-011.json)

## 미래 정보사회의 주인공이 됩시다 (1/2), page 12

Restored the opening of DACOM’s puzzle spread and its 1987 account of information networks. The entry rules and crossword follow on page 13. [Page record](unlisted-012.json)

## 미래 정보사회의 주인공이 됩시다 (2/2), page 13

Restored DACOM’s 9-by-9 puzzle, all 31 clues, entry rules, dates and four prize tiers. The numbered cells and central DACOM panel are preserved. [Page record](unlisted-013.json)

## 대우전문점·제믹스랜드 개장 축하할인 대잔치, page 14

Restored KPC’s store-opening advertisement, including both FC-80U sets, three drive models, the FB-202 price reduction and the retail directory. [Page record](unlisted-014.json)

## 현금가격 분할판매, page 120

Restored Hwasin Electronics’ graduation sale, rental terms, computer and peripheral prices, shop map and detachable CRT-filter coupon. [Page record](unlisted-120.json)

## 어떤 프로그래밍 언어를 쓰십니까?(5) : 객체 지향적 프로그래밍 언어, pages 109–119

Restored all four parts, the historical timeline, six numbered figures, margin illustrations and message, Pascal and Ada examples. The reading notes document the differing conditional and loop on page 118 and the printed Ada punctuation. The [article receipt](0013.json) records a match across 462 files in two independent exports.

## LIFE PC/16⁺ XT, AT!, page 124

Restored the Life Computer System advertisement below the domestic news section, including all 15 hardware and operating-system comparison rows. [Page record](unlisted-124.json)

## 프로그램 지정공모 제1주제·제2주제, page 125

Restored the editors’ two standing calls for reader submissions, covering calculator programs and methods for implementing memory-resident programs. [Page record](unlisted-125.json)

## 국내뉴스, pages 121–124

Restored the affordable-PC lead, its 12-row hardware table, the event reports, industry news and company notices. Checked the continuations across columns and retained the printed discrepancy among the development funding figures. The Life Computer System advertisement has its own record. The [article receipt](0029.json) records a match across 268 files in two independent exports.

## 신제품소개, pages 126–127

Restored the six hardware and software entries, specification and feature lists, vendor contacts and the Palantir 3.0 screen. The selected menu label is washed out and marked for volunteer review. The [article receipt](0030.json) records a match across 160 files in two independent exports.

## IBM & APPLE 전시판매!!, page 131

Restored Elite Computer’s Apple and IBM sales advertisement and customer-service flowchart. [Page record](unlisted-131.json)

## 마이크로 소프트웨어 과월호가 조금은 남았습니다., page 133

Restored the magazine’s back-volume ordering notice, its stock cutoff and the dates of the two back-article indexes. [Page record](unlisted-133.json)

## 해외뉴스, pages 128–130

Restored nine international news reports, including the three anticipated IBM models, biometric identification, the 20 MHz 80386, laptop forecasts and Soft PC. Recorded the readable Dataquest graphic labels and the limits of the printed chart. The [article receipt](0031.json) records a match across 149 files in two independent exports.

## 정보지안내, page 133

Restored all five periodical listings, their contacts and tables of contents. Checked the final listing across the column break and preserved the separate back-volume notice. The [article receipt](0032.json) records a match across 84 files in two independent exports.

## 신간안내, page 135

Restored the Pascal, computing English and digital circuit design reviews, with cover regions, contributor lines, prices and page counts. Preserved the circuit design author-name discrepancy between the cover and review. The [article receipt](0033.json) records a match across 59 files in two independent exports.

## 초대합니다 · 극동시스템 컴퓨터복덕방, page 138

Restored the Kukdong System advertisement and its map. The printed room number differs from the shorter notice on page 139. [Page record](unlisted-138.json)

## 극동시스템 복덕방 · 삼신 컴퓨터 이전 안내, page 139

Restored the two advertisements sharing the classifieds and corrections page, preserving the printed Kukdong office number and the Samsin relocation map. [Page record](unlisted-139.json)

## 복덕방, pages 137–139

Restored all 28 classified notices, covering the Apple, MSX, SPC-1000 and miscellaneous categories. Checked all six column or page continuations, the printed price guide and the exclusion of neighboring material. The [article receipt](0034.json) records a match across 213 files in two independent exports.

## 디버깅 룸, 게시판, page 139

Restored the two February errata, including the distinction between 9800H and D800H, and the bulletin on postponed installments, contributor payments, and March diskette and tape contents. The [article receipt](0035.json) records a match across 32 files in two independent exports.

## 호산컴퓨터 워드프로세서 · 형제컴퓨터 기종교환, page 145

Restored Hosan’s word processor demonstration and Brother Computer’s trade-in advertisement, including both sellers’ terms and addresses. [Page record](unlisted-145.json)

## 애독자광장, pages 140–141

Restored four readers’ letters and all four editorial replies, including the fore-edge indexing proposal and the forum submission instructions. The [article receipt](0036.json) records a match across 130 files in two independent exports.

## QA, pages 142–143

Restored five questions and replies, both Triple Dump samples, four printed MSX graphics keys and all ten CP/M keyboard mappings. Checked the D049H loader correction against the printed 52H byte. The [article receipt](0037.json) records a match across 143 files in two independent exports.

## 청계천 사람들, page 144

Restored the market column, its report on shops moving within Sewoon Arcade, and the illustrated profile of Hyeopjin’s custom cable business. The [article receipt](0038.json) records a match across 61 files in two independent exports.

## 대은 컴퓨터 (용어·실무) 대사전, page 132

Restored Daeun’s computing dictionary advertisement and its 24-book catalogue, including the forthcoming C programming title. [Page record](unlisted-132.json)

## 크라운版 IBM PC 베스트셀러 · APPLEⅡ, page 134

Restored Crown Publishing’s two catalogue sections, including book descriptions, prices, authors and page counts where printed. [Page record](unlisted-134.json)

## 도서출판 성안당 발행 컴퓨터도서안내, page 136

Restored Seongandang’s 24-book catalogue, with the original descriptions, credits, prices and ordering information. [Page record](unlisted-136.json)

## 광화문 O/A시스템 · 취급품목, page 150

Restored the first half of the Gwanghwamun O/A System spread, including the PC-8000 and PC-16000 model names and the offer to develop business software. [Page record](unlisted-150.json)

## 광화문 O/A시스템 · 개점 안내, page 151

Restored the second half of the shop-opening advertisement, including all three purchaser benefits, the six map labels and the former shop name. [Page record](unlisted-151.json)

## Hercules Hangul guide, pages 146–153 and 180

Restored 66 regions across nine pages, including the keyboard and help screen, the four drawn samples in Kim Jeong-su’s essay, the video memory diagrams and the explanation of all sixteen listings. The sentence about the second character row on page 153 continues in the lower panel of page 180. The guide and printed panels disagree on the numbering of the font and initialization listings. Both numberings are recorded in the [guide receipt](0014-guide.json). The listing transcription is in progress.

## Hercules Hangul font dumps, pages 161–163

Transcribed all six panels of listings 12 and 13. The 240 Roman-font rows and 98 Korean-font rows each contain sixteen bytes. Checked the row addresses from the scans, compared two character readings, visually reviewed the disagreements and recorded the smudged digit on page 162. Both byte streams were decoded from the archived text and matched the lengths and checksums in the [font receipt](0014-fonts.json).

## Hercules Hangul assembly listings 1–11, pages 154–161

Restored the declarations, CRT and keyboard tables, keyboard handler, display and printer routines, and initialization. Checked all 25 row addresses and counted both keyboard tables from the printed data. The old-Hangul table continues at the top of the facing column. Its printed label differs from the symbol used by the keyboard handler. The [listing receipt](0014-listings-01-11.json) records this and two other source discrepancies.

## Hercules Hangul listings 15 and 16, pages 164–171

Transcribed the font-file reader and the main resident display program through its final entry point on page 171. Their 162 and 1,172 source lines include the Korean comments, screen routines, interrupt dispatch, and file declarations. The [listing receipt](0014-listings-15-16.json) identifies both transcriptions and their source regions.

## 허큘레스용 기울여 풀어쓰기 한글, pages 146–171 and 180

Restored the guide, essay, figures and all sixteen listings. The printed font tables made it possible to read the 21-line startup message in its own slanted Hangul. Its [message receipt](0014-message.json) records the 1,521 recovered bytes and the uncertain strokes in the developer credit. The listing download matches the article code blocks line for line. The [article receipt](0014.json) records a match across 512 files in two independent exports.

## 희망전자개발 · 국민보급형 PC, page 181

Restored the 16-bit PC announcement with its nine specifications and its two recruitment notices. [Page record](unlisted-181.json)

## CLEANUP 프로그램의 제작, pages 172–180

Restored the DOS program segment prefix and file control block diagrams, both eight-row DEBUG dumps, the step-by-step listing panels and the complete printed CLEANUP.ASM source. The article notes the conflicting service numbers in the prose and listing. The listing download matches its reviewed source blocks. The [article receipt](0015.json) records a match across 306 files in two independent exports.

## 삼일전자 · 286-EXTRA, page 201

Restored the Samil Electronics 286-EXTRA advertisement, its AT configuration and the separate prices for the two XT models. [Page record](unlisted-201.json)

## 프로그램 지정공모 · 계산기 프로그램과 램상주 프로그램, page 205

Restored both competition briefs and their submission criteria, including the discussion of resident programs on IBM PC, MSX, Apple and SPC-100. [Page record](unlisted-205.json)

## 진컴퓨터 · 큐컴퓨터 · 삼인컴퓨터, page 206

Restored three Sewoon computer shop advertisements and the cartoon about a broken abacus. The printed advertising index points to page 205 for the three shops. [Page record](unlisted-206.json)

## 편집후기 · 광고색인표 · 판권, page 240

Restored all six signed editorial notes, the printed advertising index and the publication details for March 1, 1987. [Page record](unlisted-240.json)

## 정보시대의 책들 · 정기구독 우편엽서 앞면, page 241

Restored the four-book catalogue and the address side of the subscription postcard, including its postage authorization. [Page record](unlisted-241.json)

## 독자 의견 · 정기구독 신청서와 안내서, page 242

Restored the reader feedback questions, three-publication subscription form, payment instructions and subscriber benefit on the reverse of the card. [Page record](unlisted-242.json)

## BYTE전자 · COMPUTER 전산소모품 · 수리 & 중고, page 188

Restored BYTE Electronics’ retail and repair shop notice under the Edlin lesson, including both shop addresses and the installment offer. [Page record](unlisted-188.json)

## 쉬운 MS-DOS, pages 182–188

The seven-page Edlin lesson includes the editing transcript, keyboard functions, buffer diagrams and command examples. The listing download matches the reviewed command blocks. The [article receipt](0016.json) records a match across 308 files in two independent exports.

## 데이터베이스 : RDB의 표현수법, pages 189–193

The final installment compares queries and output programming in dBASE III, R:BASE 5000 and Informix 3.3. The article preserves the eight figure captions and labels, worked examples and four-part series index. The [article receipt](0017.json) records a match across 250 files in two independent exports.

## IBM-PC 유틸리티 디스켓 #1, page 193

Restored the order instructions and all seven utilities with the volume month and page cited for each. [Page record](unlisted-193.json)

## 국내 PC의 역사, pages 202–204

Transcribed the seven dated sections for 1981 through 1987 and their photo captions. The year breaks, column continuations and the contemporary forecasts were checked on the page images. The [article receipt](0019.json) records a match across 135 files in two independent exports.

## 글방 컴퓨터 · 집현전 新 S/W 140選, page 22

Transcribed all 136 numbered products, including the jump from 90 to 100, the catalogue key and membership notices. [Page record](unlisted-022.json)

## 글방 컴퓨터 TURBO-AT 特価187만원, page 23

Restored the XT and AT configurations, twelve options, the RATS seminar and all seven delivery references. [Page record](unlisted-023.json)

## 설치 프로그램, pages 226–227

Checked the three source blocks in the two Turbo Pascal examples against their printed panels. The combined example has an unclosed comment and omits a variable declaration in print. The listing download preserves those readings. The [article receipt](0023.json) records a match across 86 files in two independent exports.

## 동화컴퓨터 · 電信電話硏究, page 27

Restored the HEAD hardware and software notice and the journal subscription advertisement. [Page record](unlisted-027.json)

## 마이크로소프트웨어 프로그램 디스켓(애플용), page 72

Restored the Apple diskette catalogue, with the 1984–1986 education, business and games lists, CP/M collection and nine separately priced packages. [Page record](unlisted-072.json)

## 과월호 디스켓을 판매합니다 · MSX용 프로그램 디스켓, page 73

Transcribed the five Apple utility columns, all three MSX lists and the ordering details. [Page record](unlisted-073.json)

## 국가기술자격 정보처리통신강좌안내, page 77

Restored both qualifications, course and enrollment information, and the former and current academy names. [Page record](unlisted-077.json)

## 보문전자 · 전자두뇌와 색의 조화, page 81

Restored the Cosmic Color applications advertisement, product key and contact panel. [Page record](unlisted-081.json)

The original-resolution monitor inset on page 81 reads “끊임없이 창조하는 보문전자—”. Its [page record](unlisted-081.json) now includes the checked slogan.

## 미성전자 ATOM KIT, page 87

Restored the Z-80 home video game kit advertisement and its four regional dealer notices. [Page record](unlisted-087.json)

## 광화문 O/A 시스템 · 바이트전자, page 97

Restored the Gwanghwamun Apple House name and telephone change and the neighboring BYTE Electronics advertisement. [Page record](unlisted-097.json)

## 원을 이용한 그래픽(3), pages 209–212

Restored all 21 figures and both IBM BASIC listings, including the adjacent Apple and MSX substitutions. The printed epicycloid y equation and hypocycloid denominator differ from the program code. The reading records both discrepancies. The [article receipt](0020.json) records a match across 182 files in two independent exports.

## 애플에서의 획기적인 한글, page 21

Restored the Apple Hangul board advertisement beneath the contest roster, with its four connector labels and price. [Page record](unlisted-021.json)

## 오토캐드를 써보자(2), pages 194–200

Checked all 90 hardware entries, the seven software disks and bonus disk, four device figures, eight printed menu screens and each numbered menu function. The [article receipt](0018.json) records a match across 226 files in two independent exports.

## Article ownership on page 180

The [source survey](source-location-survey.json) now includes both the CLEANUP ending and the Hercules continuation in the page owners. Independent article receipts corroborate the regions selected by each article.

## 정보시대의 책들 · MS-DOS 핸드북, page 233

Restored the two MS-DOS book notices beside the article figures. [Page record](unlisted-233.json)

## 주식회사 씨스템코리아 이전안내, page 239

Restored the System Korea relocation notice and the labeled Yeouido street map beneath the final MSX source panel. [Page record](unlisted-239.json)

## Supplementary source accounting for March 1987

Checked the 51 supplementary transcriptions and the printed contents against the source survey. The [dispositions receipt](unlisted-dispositions.json) identifies 37 full pages outside article packages, 15 pages shared with an article or its title evidence, and six paired advertisements or forms. Article and cover-to-cover rebuild verification is recorded separately.

## CP/M에서 임의의 섹터를 읽고 쓰려면, pages 213–225

The five numbered listings cover the BIOS vectors, sector access, directory display and the UCSD text-transfer program. Both sector-order tables and all 256 bytes in the printed directory example were checked. The [article receipt](0022.json) records a match across 367 files in two independent exports.

## MSX터보 섹터 에디터, pages 228–239

Both sideways Pascal listings, both short examples and figures 2–9 were transcribed. The program continues through the upper panel first on page 236. The article is partial because the cited main-menu figure is absent. Figures 8 and 9 retain their printed captions and screens. The [article receipt](0024.json) records a match across 259 files in two independent exports.

## March 1987 volume assembly

The [assembly receipt](volume-assembly.json) accounts for all 44 contents entries, including 34 article packages and ten headings. Article evidence uses 203 numbered pages. The other 37 numbered pages and all four cover faces have individual dispositions. The contents and 51 supplementary records include panels on 15 shared pages. Pages 139 and 180 each belong to two articles.

## March 1987 cover-to-cover verification

Two independent builds of the supplied volume matched byte for byte across 8,834 files. The second build used 34 independently rebuilt article packages and the independently rebuilt four-face cover package. All 16 listing downloads matched the reviewed code line for line. The export passed the standalone check and all 19 cover and volume regression tests passed. There are 32 readable articles and two partial records. The missing reader postcard at pages 207–208 and the missing figure 1 in the MSX article are documented at their respective entries. [Volume verification receipt](../1987-03-whole-issue.json)

To reproduce the March export from the repository root, materialize its components and build into a fresh directory under `work/`.

```sh
.venv/bin/python -m tools.pdf_restore.page_issue archive/scans/1987-03/packages/issue/selection.json
.venv/bin/python -m tools.pdf_restore.image_issue --recipe archive/scans/1987-03/packages/issue/recipe.json --output work/scan-restoration/1987-03-check
.venv/bin/python -m tools.pdf_restore.image_issue --check --output work/scan-restoration/1987-03-check
```
