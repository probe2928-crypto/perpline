# 스토리보드 — Perpline "Ranked by what you pay." (9:16, 1080×1920, 15.0초)

> 최종 렌더(15.0초)는 v2에서 렌더 심사 r1–r3을 거쳐 바뀌었다: 토글 0.2초 ON → 막대 수축 0.45–0.95 → 재정렬 1.02–1.45 착지(헤드·표 머리·1위 강조 동시) → 오퍼 1.7초 → 실제 표 시트 3.5–5.45(1.2배 푸시, Rebate 60% 원) → $200 5.3초(중앙) → $88 6.55초 → 엔드 10.3초(왼쪽 정렬, 순위 3줄, CTA "Get your rebate link →", 12.6초 눌림). 변경 내역은 MEETING.md.

- 상품/기능: 가이드 「The lowest futures fees are not on the price list.」(`/guides/lowest-futures-fees.html`, 12/6 공개). 지난 Perpline 편: 11/10 수수료 페이백, 11/20 계산기, 11/27 손익분기. 이번 = **6개 거래소 순위가 리베이트 뒤 뒤집힌다**.
- 숫자(전부 가이드 본문 그대로): 진입 등급 테이커 OKX 0.05% · Gate 0.05% · BingX 0.05% · BTCC 0.055% · Bitget 0.06% · Bitunix 0.06%. Perpline 리베이트 BTCC 60 · Gate 50 · Bitunix 55 · BingX 45 · OKX 40 · Bitget 40%. 리베이트 후 테이커 BTCC 0.022 · Gate 0.025 · Bitunix 0.027 · BingX 0.0275 · OKX 0.03 · Bitget 0.036%. 월 비용($10,000 포지션 월 20회, 시장가 양쪽): 정가 최저 $200(OKX·Gate·BingX) vs BTCC 리베이트 후 $88. 확인일 23 Nov – 1 Dec 2026.
- 실물 소재: 가이드 페이지의 실제 순위표를 로컬에서 Playwright로 캡처(로고·BTC 시세·채팅·하단 바 숨김). 0–5초 순위표는 사이트 표와 같은 서체·색으로 코드 렌더.
- 거래소 이름은 글자로만(로고 없음). 톤: 종이 #FBF4EC · 잉크 #111 · 클라인 블루 #1F2FA0 · 다운 레드 #9B2335, DM Serif Display + Jost.

## v2 (CD r1 7.0 → 재정렬 1.75초 착지 · 0프레임 정리 · 상품(가입 → 리베이트)을 3초 안에 · 캡처 1.8초로 다른 정보 · 엔드 CTA 상품 중심) — 15.0초

| 시간 | 화면 | 카피(영어) | 모션 | 사운드 |
|---|---|---|---|---|
| 0.0 | 종이 풀블리드. 모노 `PERPLINE · FUTURES FEES` + 헤드 DM Serif 88px 2줄 "The cheapest fee isn't" / "*on the price list.*"(레드 이탤릭). 표 머리 `RANKED BY LIST PRICE · TAKER` + 오른쪽 큰 토글(OFF) `PERPLINE REBATE`(Jost 600 34). 6줄 순위표(줄 높이 128): 순위(DM Serif 60) · 이름(Jost 600 50) · 잉크 막대(0부터, 0.06% = 600px) · 값(Jost 600 44). **0프레임 완성** | 위 | 0.25에 토글 위 탭 링 | 앰비언스 |
| 0.35–0.6 | 토글 ON(블루) | — | expo.out | 클릭 |
| 0.6–1.15 | **결정적 순간 1**: 6개 막대 동시 수축(잉크→블루), 값은 0.95에 한 번에 교체(0.05%→0.025% 등). 칩·해치 없음 | — | power2.inOut 0.55 | 하강 스윕 |
| 1.1–1.75 | **결정적 순간 2**: FLIP 재정렬. BTCC 4→1, Bitunix 6→3, OKX 1→5, Bitget 5→6. 1.75 착지 프레임에 순위 숫자·표 머리 `RANKED BY WHAT YOU PAY`·헤드 "Same six exchanges." / "*New order.*"(블루) 동시 교체 | 위 | power3.inOut 0.65 | 착지 히트(가장 강함) |
| 1.75–3.6 | BTCC 줄 블루 바탕·흰 글자, 다른 줄 디밍 0.5. 표 아래 오퍼(Jost 500 42, 2줄): "Sign up through Perpline." / "Get up to 60% of your fees back, weekly in USDT." 카메라 1.0→1.035 연속 푸시 | 위 | 줄 페이드+상승 0.4 | 딩 1회 |
| 3.6–5.5 | 실제 가이드 페이지 표 캡처(Rebate 열 포함, 6행) 종이 시트로 올라옴, Rebate 열 `60%`에 블루 원 마커(4.3), 미세 푸시. 캡션 모노 `THE REAL TABLE · PERPLINE.TECH` | 위 | 0.5 + 푸시 | 휘시, 펜 |
| 5.5–8.8 | **달러 박자**: 모노 `SAME TRADES · ONE MONTH*` → `$200` (잉크, 200px, 라벨 "Cheapest list price") / `$88` (블루, 200px, 라벨 "BTCC after the 60% rebate"). 7.0에 $200 취소선과 $88 등장이 한 동작. 각주 "*$10,000 position, 20 round trips, market orders. Arithmetic, est." | 위 | 0.45 + 0.5 | 펜 스윕 + 틱 |
| 8.8–15.0 | **엔드(4층)**: `PERPLINE` 워드마크 + 헤드 DM Serif 96 "Ranked by what you pay." → 미니 순위표 3줄(BTCC 0.022 · Gate 0.025 · Bitunix 0.027, 블루 막대) → 블랙 CTA "Get your rebate link →" + `perpline.tech` (9.6 착지) → 고지 26px 2줄 "Entry-tier rates, checked 23 Nov – 1 Dec 2026. Rebate is an effective figure, paid by Perpline. High risk. Not financial advice. Not for KR / US residents." 무게 중심 y≈900. 미니 표 막대에 0.8초 시엔 1회(11.5), 화살표 미세 이동 | 위 | 스태거 0.08 | 엔드 화음 |

## v1 (CD r1 7.0, 참고용)

| 시간 | 화면 | 카피(영어) | 모션 | 사운드 |
|---|---|---|---|---|
| 0.0 | 종이 풀블리드. 위 모노 `PERPLINE · FUTURES FEES` + 헤드 DM Serif 104px "The cheapest fee" / "*isn't on the price list.*"(다운 레드 이탤릭). 아래 y 640–1420 **순위표 완성 상태**: 6줄(줄 높이 130), 왼쪽 순위 숫자(DM Serif 64) · 거래소 이름(Jost 600 54) · 잉크 막대(폭 = 요율 비례, 0.06% = 560px) · 오른쪽 값 `0.05%`. 표 머리 `RANKED BY LIST PRICE · TAKER` | 위 | 순위표 머리 아래 얇은 스캔 라인이 위→아래로 한 번 흐름(0–1.2) | 낮은 앰비언스 + 틱 |
| 1.2–1.7 | 표 위 오른쪽 토글 `AFTER PERPLINE REBATE` 등장, 1.6에 ON(사이트 토글 모양, 블루) | — | expo.out | UI 클릭 |
| 1.7–2.5 | **결정적 순간 1(막대)**: 6개 막대가 동시에 각자 리베이트만큼 줄어듦(잉크 → 블루), 줄 끝에 작은 칩 `−60%` 등. 값은 2.3에 한 번에 교체(0.05% → 0.025% 등, 중간값 없음). 줄어든 부분은 옅은 해치로 0.3초 남았다 사라짐 | — | power2.inOut 0.8 | 상승 스윕 |
| 2.5–3.3 | **결정적 순간 2(재정렬)**: 줄이 새 순위로 미끄러짐(FLIP). BTCC 4→1(위로 3칸), Bitunix 6→3, OKX 1→5, Bitget 5→6. 순위 숫자는 착지 프레임에 교체. 착지 3.3, 정수 초 피함. **같은 프레임(3.3)**에 표 머리 `RANKED BY WHAT YOU PAY · TAKER AFTER REBATE`, 헤드 교체: "Same six exchanges." / "*New order.*"(블루 이탤릭) | 위 | power3.inOut 0.8, 줄마다 0.03 스태거 | 휘시 + 착지 틱 6 |
| 3.3–5.2 | 1위 줄 BTCC 강조: 줄 바탕 블루, 글자 흰색, 값 `0.022%` 크게(64px), 칩 `60% BACK`. 다른 줄 디밍 0.45. 카메라 1.0→1.04 연속 푸시(정지 없음) | 줄 아래 작은 줄: "Market orders · effective, after the rebate" | 0.4 | 딩 1회 |
| 5.2–8.4 | 실제 가이드 페이지 표가 종이 시트로 아래에서 올라옴(그림자, 864px 폭). 표 1행 "1. BTCC … 0.022%"에 블루 밑줄 그어짐(5.9). 시트 미세 푸시 1.0→1.05 | 위 캡션 모노 `THE FULL RANKING · FREE GUIDE` | 0.6 + 연속 푸시 | 휘시, 펜 스윕 |
| 8.4–11.2 | **두 번째 박자(달러)**: 시트 퇴장 → 종이 위 두 줄 대비. 위 "Cheapest list price" `$200`(잉크, DM Serif 200px) / 아래 "BTCC after the 60% rebate" `$88`(블루, 200px). 두 값은 처음부터 최종값, 줄 단위 페이드+상승. 위에 모노 `ONE MONTH · $10,000 × 20 ROUND TRIPS · MARKET ORDERS`. 9.6에 `$200` 줄에 취소선이 그어짐 | 위 | 0.45 스태거 0.25, 취소선 0.4 | 틱 2, 펜 스윕 |
| 11.2–16.0 | **엔드(4층)**: `PERPLINE` 워드마크(Jost 500 자간 .42em) → 블루 DM Serif 230px `0.022%` + "BTCC taker after the 60% rebate · lowest of six" → 블랙 CTA 버튼 "Compare all six after rebates →" + `perpline.tech` → 고지 24px "Entry-tier USDT perpetual rates checked 23 Nov – 1 Dec 2026. Rebate paid weekly in USDT by Perpline; rates are effective figures. Futures trading is high risk. Not financial advice. Not for KR / US residents." 무게 중심 y≈900. 13.0 이후 홀드, 화살표만 미세 이동 | 위 | 스태거 0.08 | 엔드 화음 |

체크: 0프레임 = 훅 문장 + 완성된 순위표 / 3초 안에 '리베이트 후 순위가 바뀐다'(3.3 착지) / 무음 이해 / 금지: 수익 보장·투자 권유 없음, 판매가 없음(수수료는 요율·비용), 로고 없음 / 7초 이후에도 두 박자(달러 대비 → 엔드)로 정지 최소화.
