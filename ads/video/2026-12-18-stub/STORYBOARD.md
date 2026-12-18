# 스토리보드 — Perpline "Same Binance. Half the fee." (9:16, 1080×1920, 15.0초, 30fps)

- 상품/기능: Perpline에 새로 들어온 **Binance 50% 페이백**(`src/build.py` VENUES: maker 0.02 · taker 0.05 · rebate 50, 가이드 `/guides/binance-futures-fees.html` "Fees checked 11 Dec 2026"). 지난 Perpline 편: 11/10 페이백, 11/20 계산기, 11/27 손익분기, 12/8 6개 거래소 순위 → 이번은 **한 거래소, 영수증 한 장**.
- 숫자(전부 가이드 본문 그대로): 정규 계정 maker 0.02% / taker 0.05%, 50% 리베이트 후 taker 0.025%, 매주 월요일 USDT 지급. $5,000 포지션 월 20회: 시장가-시장가 $100 → $50, 지정가-시장가 $70 → $35, 지정가-지정가 $40 → $20 ("Binance after 50%", binance-vs-okx 가이드 표). taker 1회 $2.50.
- 실물 소재: 가이드 페이지 상단(제목 + 0.025% 카드 + "Sign up to Binance · 50% back" 버튼)을 로컬 파일에서 Playwright로 캡처(배너·팝업 스크립트·BTC 시세·헤더 숨김, 외부 요청 차단, 실제 서체).
- 영수증은 '예시' 그래픽(EXAMPLE 표기), 거래소 이름은 글자만, 로고 없음. 톤: 종이 #FBF4EC · 잉크 #111 · 클라인 블루 #1F2FA0 · 다운 레드 #9B2335 · 영수증 종이 #FFFDF8, DM Serif Display + Jost + Plex Mono.
- 9:16 안전 영역 x 60–930, y 260–1520. 무게 중심 y≈1000. 장면 사이 빈 프레임 0(0.2초 겹침). 정지 2초 이하. 이미 놓인 요소는 옮기지 않는다.

## v3 (CD v2 7.8 → 0프레임 '찢기 진행 중'·영수증 4덩어리·흰색 위계·시트 구간 3.8초·버튼 탭 삭제·엔드 두 박자) — 15.0초 (규격 15–20초라 13초 단축 대신 엔드를 두 박자로)

| 시간 | 화면 | 카피(영어) | 모션 | 사운드 |
|---|---|---|---|---|
| 0.0 | 클라인 블루 풀블리드. `PERPLINE` (Jost 500 48, 흰색) / 헤드 DM Serif 92 흰색 "Same Binance." / "*Half your fees back.*"(이탤릭, 흰색 100%) / 흰 영수증: 모노 30 `BINANCE FUTURES · ONE MONTH` · 모노 28 `EXAMPLE` · `FEES PAID $100.00`(Jost 600 110) · 천공선 + ✂ · 쿠폰 `PERPLINE REBATE · 50%` / `$50.00`(DM Serif 150 블루) / `BACK IN USDT · EVERY MONDAY`. **0프레임에 쿠폰이 이미 천공선 왼쪽 15%가 찢겨 들려 있음(+1.5°, 틈 12px)** — 행동 한가운데 | 위 | 카메라 1.0→1.025 연속 | 찢김 시작음 |
| 0.0–0.5 | 마저 찢기: 쿠폰 +4°, (30,40), 1.06배, 착지 0.5(그림자 깊어짐). 위 조각 −1° 반동 | — | power3.out | 찢김 + 딩(0.53) |
| 1.2–2.2 | 오퍼 2줄 Jost 500 46 흰색 75% "Open Binance through Perpline." / "50% back in USDT, every Monday." | 위 | 페이드+8px, 스태거 0.12 | 틱 |
| 2.45 | `$100.00` 다운 레드 취소선 | — | 0.3 | 펜 |
| 3.9–4.4 | 영수증 위로 퇴장 + 실제 가이드 페이지 크롭 시트가 아래에서(0.2 겹침), 캡션 `THE REAL PAGE · PERPLINE.TECH` | 위 | power3.out | 휘시 |
| 4.4–8.2 | 시트 연속 푸시 1.0→1.06 + 미세 팬. **이벤트 2개만**: 5.05 `0.025%` 블루 손그림 원 / 6.8 스탬프 `CHECKED 11 DEC 2026` | 위 | 펜 0.35 / 스탬프 0.2 | 펜, 톡 |
| 8.0–8.25 | 푸시스루: 시트 종이가 화면 전체로(clip-path, power3.in) | — | | 휘시 |
| 8.25–10.2 | **엔드 박자 1(약속)**: 종이 바탕, `PERPLINE` + 헤드 DM Serif 104 "Same Binance." / "*Half your fees back.*"(블루) 이미 완성. 8.4–8.9 **처음의 쿠폰**이 아래에서 들어와 −3°로 놓임(y 900–1230, `$50.00`) | 위 | expo.out 0.5 | 착지 톡 |
| 10.2–15.0 | **엔드 박자 2(행동)**: 10.2 블랙 CTA "Get the Binance 50% link →" + `perpline.tech`(y 640–800, 자리는 처음부터 비워 둠 — 기존 요소 이동 없음) / 10.8 고지 34px 3줄 y 1310–1500 / 12.4 CTA 눌림(유일한 클릭 제스처) / 13.2 화살표 미세 이동 / 카메라 1.0→1.015 | 위 | 페이드+상승 0.4 | 엔드 화음, 클릭 |

## v2 (CD v1 6.6 → 0프레임 블루 풀블리드·영수증 4줄·천공선 처음부터·찢기 0.25–0.75·헤드 "Half your fees back."·워드마크 48px·장면 3개·고지 34px·엔드 4.6초·쿠폰 $50.00 수미상관) — 15.0초

| 시간 | 화면 | 카피(영어) | 모션 | 사운드 |
|---|---|---|---|---|
| 0.0 | **클라인 블루 #1F2FA0 풀블리드**. y 270 `PERPLINE` (Jost 500 48, 자간 .3em, 흰색). 헤드 DM Serif 92 흰색 2줄 "Same Binance." / "*Half your fees back.*"(이탤릭, 피치 #F6D3B3) y 340–560 — **0프레임에 완성**. y 760–1500 흰 영수증(폭 720, x 180–900, −1.5°, 깊은 그림자, 위아래 톱니): 모노 30 `BINANCE FUTURES · ONE MONTH` / 모노 26 `EXAMPLE · $5,000 × 20 ROUND TRIPS · TAKER 0.05%` / `FEES PAID` + `$100.00`(Jost 600 110, 잉크) / **천공 점선 + ✂ (처음부터 보임)** / 쿠폰: 모노 28 `PERPLINE REBATE · 50%` · `$50.00`(DM Serif 150, 클라인 블루) · 모노 28 `BACK IN USDT · EVERY MONDAY` | 위 | 0.0부터 카메라 1.0→1.025 연속 푸시 | 룸톤 + 종이 바스락 |
| 0.25–0.75 | **결정적 순간: 찢기**. 쿠폰이 천공선을 따라 찢겨(톱니 clip-path) +4° 회전, (30,40) 이동, 1.0→1.06 앞으로. 위 조각은 −1° 반동 후 정지. 착지 0.75에 쿠폰 그림자 깊어짐 | — | power3.out 0.5 | 종이 찢김 + 착지 딩(0.78) |
| 1.3–2.3 | 헤드 아래 y 600 오퍼 2줄 Jost 500 46 흰색 90%: "Open Binance through Perpline." / "50% back in USDT, every Monday." 2.3 완독 | 위 | 줄 페이드+8px 상승 0.35, 스태거 0.12 | 틱 |
| 2.45 | 영수증 `$100.00`에 다운 레드 취소선(0.3초) | — | power2.inOut | 펜 스윕 |
| 3.9–4.4 | 영수증·쿠폰이 위로 퇴장(0.35, power3.in), 0.2초 겹쳐 **실제 가이드 페이지 크롭 시트**(제목 "Binance futures fees, and how to pay less." + 카드 "Binance · 50% rebate / 0.025% / Binance taker you effectively pay after the 50% rebate (standard 0.05%)" + 버튼 "Sign up to Binance · 50% back")가 아래에서 올라옴. 시트 폭 870(x 60–930), 본문 글자 34px 이상, 그림자. 시트 위 블루 바탕에 모노 30 흰색 `THE REAL PAGE · PERPLINE.TECH` | 위 | power3.out 0.5 | 휘시 |
| 4.4–10.2 | 시트 연속 푸시 1.0→1.06 + 위→아래 미세 팬(카드 숫자 → 버튼). 이벤트 1.4–1.5초 간격: 5.05 `0.025%` 둘레 클라인 블루 손그림 원 / 6.55 "(standard 0.05%)" 아래 다운 레드 밑줄 / 8.05 버튼 위 탭 링 + 버튼 눌림 0.97 / 9.3 시트 오른쪽 아래 작은 스탬프 `CHECKED 11 DEC 2026`(모노 28, 블루 테두리) | 위 | 펜 0.35, 탭 0.3 | 펜 2, 클릭, 스탬프 톡 |
| 10.15–10.4 | **푸시스루**: 시트의 종이색이 화면 전체로 번짐(시트 사각에서 full-bleed로 clip-path inset 0.25초 power3.in). 엔드는 번짐 전에 이미 완성 | — | power3.in | 휘시 |
| 10.4–15.0 | **엔드(4층, 종이 #FBF4EC)**: y 270 `PERPLINE` + 헤드 DM Serif 104 잉크 "Same Binance." / "*Half your fees back.*"(클라인 블루) → 블랙 CTA 버튼 "Get the Binance 50% link →"(Jost 600 44) + `perpline.tech` (y 640–800) → **처음의 쿠폰**이 아래에서 들어와 −3°로 놓임(10.5–11.0, y 900–1230: `PERPLINE REBATE · 50%` / `$50.00` / `BACK IN USDT · EVERY MONDAY`) → 고지 34px 3줄 y 1310–1500 "Example: $5,000 × 20 round trips, taker 0.05%. Futures are high risk. Not financial advice. Not for KR / US residents." 12.4 CTA 눌림, 13.2부터 화살표 미세 이동, 카메라 1.0→1.015 | 위 | 쿠폰 0.5 expo.out | 엔드 화음 |

체크: 0프레임 = 워드마크 + 완성된 헤드 2줄 + $100/$50 영수증(블루 위 흰 종이, 최고 대비) / 0.75 찢기 착지, 2.3 오퍼 완독(3초 안) / 무음 이해 / 고지 34px 4.6초 / 금지 항목 없음 / 정지 2초 이하(시트 구간 이벤트 1.5초 간격).

## v1 (CD 6.6, 참고용)

| 시간 | 화면 | 카피(영어) | 모션 | 사운드 |
|---|---|---|---|---|
| 0.0 | 종이 풀블리드. 위 모노 `PERPLINE · BINANCE FUTURES` (y 262). 헤드 DM Serif 96 "Same Binance."(y 300–400), 둘째 줄 자리는 비워 둠. 아래 y 640–1500 **완성된 영수증**(폭 760, x 160–920, −1.5° 기울기, 그림자, 위아래 톱니 가장자리): `FUTURES FEES · ONE MONTH · EXAMPLE` / `BINANCE · REGULAR ACCOUNT` / `$5,000 × 20 ROUND TRIPS · MARKET ORDERS` / 체결 4줄 `01 OPEN TAKER 0.05% $2.50`… / `··· 36 more fills` / 굵은 합계 `FEES PAID  $100.00`(Jost 600 64) / 천공선(아직 안 보임) / 아래 쿠폰 칸 `PERPLINE REBATE 50%` · `$50.00`(DM Serif 130, 클라인 블루) · `BACK IN USDT · EVERY MONDAY`. **0프레임 완성·밝음** | 위 | 0.0부터 카메라 1.0→1.02 연속 푸시 | 낮은 룸톤 + 프린터 틱 |
| 0.15–0.45 | 합계와 쿠폰 사이 천공 점선이 왼→오로 그려짐, 오른쪽 끝에 가위 기호 ✂ 하나 | — | linear 0.3 | 천공 틱 8회 |
| 0.55–1.1 | **결정적 순간: 찢기**. 쿠폰(아래 1/3)이 천공선을 따라 찢겨(톱니 가장자리 clip-path) 아래·오른쪽으로 4° 회전하며 앞으로(1.0→1.08) 나옴. 위 영수증은 그대로 | — | power3.out 0.55 | 종이 찢김(필터 노이즈 + 크랙클) |
| 1.15 | 착지 프레임에 헤드 둘째 줄 "*Half the fee.*"(클라인 블루 이탤릭) 페이드+8px 상승 0.25 | Same Binance. / *Half the fee.* | expo.out | 딩 1회 |
| 1.7–3.4 | 헤드 아래(y 540) 오퍼 줄 Jost 500 40 "Open Binance through Perpline." / "50% of your futures fees back, weekly." 영수증 합계 `$100.00`에 레드 취소선(2.4) | 위 | 줄 페이드+상승 0.35, 스태거 0.1 | 펜 스윕 |
| 3.3–6.5 | 쿠폰을 남기고 영수증 위쪽이 위로 퇴장, 동시에 **실제 가이드 페이지 캡처 시트**(제목 "Binance futures fees, and how to pay less." + 0.025% 카드 + 버튼)가 아래에서 올라옴(그림자). 시트 폭 930, 1.0→1.08 연속 푸시. 4.25에 `0.025%` 둘레에 클라인 블루 손그림 원, 5.25에 버튼 "Sign up to Binance · 50% back" 밑줄. 캡션 모노 `THE REAL PAGE · PERPLINE.TECH` | 위 | 0.5 power3.out + 푸시 | 휘시, 펜 2회 |
| 6.3–9.8 | **청구서 3줄**(새 장면, 투명 바탕으로 0.2초 겹침): 모노 `SAME 20 ROUND TRIPS · $5,000 · ONE MONTH`. 세 줄(y 480–1250): 라벨(Jost 36, muted) "Market in, market out" / "Limit in, market out" / "Limit in, limit out" + 잉크 막대(길이 ∝ 정가) + `$100`·`$70`·`$40`(DM Serif 96) → 각 막대가 절반으로 줄며 클라인 블루 `$50`·`$35`·`$20`(DM Serif 120) 등장, 정가에 취소선. 줄 스태거 0.12, 7.35 착지. 8.2에 아래 줄 "Every fill counts — stop-losses too." 각주 28px "Binance regular-user rates 0.02% / 0.05%, checked 11 Dec 2026. Arithmetic, not a forecast. Funding excluded." 카메라 1.0→1.03 | 위 | 막대 power2.inOut 0.45 | 틱 3, 하강 스윕 |
| 9.7–15.0 | **엔드(4층)**: 위 모노 `PERPLINE` + 헤드 DM Serif 104 "Same Binance." / "*Half the fee.*" → 블랙 CTA 버튼 "Get the Binance 50% link →" + `perpline.tech` → 처음의 **쿠폰**이 아래에서 다시 들어와 −3°로 놓임(y 980–1330: `PERPLINE REBATE 50%` · `0.025%` taker · `BACK IN USDT · EVERY MONDAY`) → 고지 26px 2줄 "Effective rate on a regular Binance account. Futures are high risk. Not financial advice. Not for KR / US residents." 12.4 CTA 눌림, 화살표 미세 이동, 쿠폰 미세 부유 없음(착지 후 정지, 카메라 1.0→1.015) | 위 | 스태거 0.08, 쿠폰 0.5 expo.out | 엔드 화음 |

체크: 0프레임 = 훅 문장 + 완성된 밝은 영수증 / 1.15초에 '절반' 착지, 3초 안에 상품(Perpline으로 Binance 가입 → 수수료 50% 매주 환급) / 무음 이해 / 금지: 수익 보장·투자 권유 없음, 판매가 없음(수수료 비용만), 로고 없음, 한국 대상 문구 없음 / 7초 이후 정지 2초 이하.
