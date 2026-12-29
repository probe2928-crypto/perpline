# 스토리보드 — Perpline "The “optional” box you usually can't fill in later." (9:16, 1080×1920, 15.0초, 30fps)

- 상품/기능: Perpline 레퍼럴 링크로 거래소 계정을 열면 레퍼럴이 가입 순간에 붙고, 거래 수수료의 40–60%를 매주 월요일 USDT로 돌려받는다(`src/build.py` VENUES rebate 40–60, 사이트 문구 "get 40–60% of your trading fees back in USDT every Monday"). 근거 페이지: 새 가이드 `/guides/add-referral-code-after-sign-up.html`("Usually, no." · 거래소 9곳 표, Fees checked 7–21 Dec 2026).
- 지난 Perpline 편: 11/10 페이백, 11/20 계산기, 11/27 손익분기, 12/8 6곳 순위, 12/18 Binance 영수증 → 이번은 **가입 폼의 빈 칸 하나**(시점: 가입 직전). 영수증·쿠폰·순위 막대 재사용 없음.
- 실물 소재: 실제 가이드 페이지 표(로컬 파일 Playwright 캡처, 3x, 헤더·시세·채팅 버튼 숨김, 외부 요청 차단, 실제 서체) `assets/img/table.png`.
- 가입 폼은 **특정 거래소를 흉내 내지 않는 일반 예시**(`EXAMPLE SIGN-UP` 표기, 로고·거래소 색 없음, Perpline 서체·종이색). 거래소 이름은 실제 페이지 캡처 안의 글자로만.
- 톤: 종이 #FBF4EC · 카드 #FFFFFF · 잉크 #111 · 클라인 블루 #1F2FA0 · 다운 레드 #9B2335(잠김) · 회색 해치 #D9D1C7. DM Serif Display + Jost + Plex Mono.
- 9:16 안전 영역 x 60–930, y 260–1520. 무게 중심 y≈1000. 장면 사이 빈 프레임 0(0.2초 겹침). 정지 2초 이하. 이미 놓인 요소는 옮기지 않는다. 전환은 정수·0.5초 프레임을 피해 0.25초 이하.

## v3 (CD v2 7.6 → 0프레임 글자 축소·Referral 칸이 카드 최대 요소·잠김 '쿵'·카피 정확도·숫자 먼저·고지 보강·15.0초) — v2 표에서 바뀌는 것만

- 0.0: 헤드 2줄 — DM Serif 92 "The “optional” box" / 이탤릭 블루 72 "*you usually can't fill in later.*"(y 318–520). Email·Password 칸 높이 88, 값 #8E8378(대비 낮춤), Referral 칸 128로 카드 안 최대. 주석 모노 28 블루 `↑ THIS BOX = YOUR FEE REBATE`. 카드 y 600–1290.
- 1.0: 잠김 때 카드 전체 0.99 스케일 '쿵'(2프레임 들어갔다 4프레임 복귀, 카메라 흔들림 없음). 레드는 원 + 주석만(`↑ NO REBATE ATTACHED`), 스탬프 `LOCKED`는 잉크 2px 테두리(레드 아님). 해치·자물쇠는 회색·잉크.
- 1.15–1.5: 아래 줄 "Most exchanges list no way to add it later."
- 1.85–2.1: 카드 교체. 원은 1번 카드의 원이 그대로 이어짐(레드→블루로 색만 바뀜) — 영상 전체 손그림 원 3개(칸·OKX·BingX).
- 2.1–2.7: 새로 읽히는 것은 채워진 칸("Pre-filled by your Perpline link" + 체크)과 40–60% 칩 두 가지뿐. 아래 줄 "Open the account through Perpline." 삭제(1.85에 이전 아래 줄 퇴장).
- 2.8: 헤드 교체(0.12) "The “optional” box," / "*pre-filled by your link.*"
- 2.9–4.3 홀드(1.4초), 이후 v2와 같음(4.3 시트 → 8.2 푸시스루 → 8.45 엔드 박자 1).
- 10.3–15.0 엔드 박자 2(4.7초): CTA 10.3, 고지 10.8부터(4.2초 노출) 28px 두 덩어리 y 1210–1400: ① "Rebates of 40–60% of trading fees (rate varies by exchange), paid in USDT by Perpline. New accounts only; don't open duplicate accounts. Check the code is in before you tap Create." ② "Affiliate links. Not affiliated with the exchanges shown. Futures are high risk. Not financial advice. Not for KR / US residents." CTA 눌림 12.0, 화살표 12.8부터.

## v2 (CD v1 6.0 → 0프레임에 '돈' 연결 주석·헤드 단정 완화("usually")·혜택 2.7초 착지·두 번째 클릭 삭제·'pre-filled by your link'로 주어 통일·기울기 칩 하나·원 3개·증거 3.65초·고지 보강) — 16.0초

| 시간 | 화면 | 카피(영어) | 모션 | 사운드 |
|---|---|---|---|---|
| 0.0 | 종이 풀블리드. y 262 `PERPLINE`(Jost 500 46). 헤드 DM Serif 86 잉크 3줄 y 318–590 "The “optional” box" / "you usually can't" / "*fill in later.*"(블루 이탤릭) — **0프레임 완성**. 흰 폼 카드 0°, x 70–930 y 650–1330, 라운드 16, 1px 잉크 15% 헤어라인 + 옅은 그림자: 모노 24 `EXAMPLE SIGN-UP` / Email `you@mail.com` · Password `••••••••••` · **Referral code (optional)** 빈 칸(높이 128) + 캐럿, 둘레에 이미 그려진 블루 손그림 원 / 칸 바로 아래 모노 24 블루 `↑ THIS BOX = YOUR FEE REBATE` / 블랙 버튼 `Create account`. 커서가 (300,1160)에서 버튼으로 이동 중 | 위 | 카메라 1.0→1.03 연속. 커서 power2.inOut 0.85초 | 룸톤, 캐럿 틱 |
| 0.5 | 커서 이동 중 | — | | |
| 0.9 | 클릭 0.96 눌림 | — | | 클릭 |
| 1.0 | **결정적 순간: 칸 잠김**. 회색 대각 해치가 칸을 덮고(0.18) `— none —`, 큰 자물쇠(64px) 닫힘, 원 블루→레드. 같은 프레임에 주석 교체 → 레드 `↑ NO REBATE ON THIS ACCOUNT`. 칸 오른쪽 위 스탬프 `LOCKED`(레드 2px 테두리, 채움 없음, 모노 24) | — | 해치 power3.out / 스탬프 1.25→1 0.15 | 자물쇠 철컥, 톡 |
| 1.15–1.5 | 카드 아래 y 1370 Jost 500 40 "Most exchanges give no way to add it later." | 위 | 페이드+8px | 틱 |
| 1.5 | 홀드(읽힘) | — | 카메라 연속 | |
| 1.85–2.1 | **갈림길 B**: 잠긴 카드 왼쪽 퇴장(power3.in 0.22), 같은 자리로 두 번째 카드 오른쪽에서(power3.out 0.25, 0.05 겹침). 라벨 `EXAMPLE SIGN-UP · VIA A PERPLINE LINK`. Referral 칸 이미 채워짐: 옅은 블루 바탕 #E9EBF7 + "Pre-filled by your Perpline link" + 블루 체크 원. 원 블루 | 위 | | 휘시 |
| 2.0 | (전환 중 — 정수·0.5초 피함: 2.0 프레임은 두 카드가 반씩 보이는 대신 새 카드 80% 진입) | — | | |
| 2.25 | 헤드 2–3줄만 교체(0.12, 위로 12px): "The “optional” box," / "pre-filled" / "*by your link.*" 아래 줄 교체: "Open the account through Perpline." | 위 | | |
| 2.35–2.7 | **혜택 칩**이 채워진 칸에서 솟아 카드 오른쪽 위 밖으로 +3° 놓임(x 540–930, y 560–780): 모노 22 `PERPLINE REBATE` / DM Serif 100 블루 `40–60%` / 모노 22 `OF YOUR FEES BACK · USDT · EVERY MONDAY` | 위 | expo.out 0.35 | 착지 톡 + 2음 |
| 2.7–4.3 | 홀드(혜택 완독, 2.7초에 상품 이해). 카메라 연속 | — | | |
| 4.3–4.55 | 카드·칩 위로 퇴장, 0.2 겹쳐 실제 페이지 표 시트 아래에서. 캡션 모노 28 `THE REAL PAGE · PERPLINE.TECH` y 268 | 위 | | 휘시 |
| 4.55–8.2 | 시트 0°: 표 왼쪽 두 열 + 셋째 열 앞부분(오른쪽 가장자리 종이색 그라디언트), 폭 870, 글자 34px 이상. 위→아래 연속 팬 3.65초. 이벤트: 4.9 OKX `No` 원 / 5.7 BingX `No` 원 / 6.5 Bitget~Gate 4행 왼쪽 세로 괄호 + 모노 22 라벨 `NO ROUTE DESCRIBED` / 7.3 시트 밖 오른쪽 위 콜아웃 0° `PERPLINE NOTE` + 페이지 원문 "Usually, no."(DM Serif 110) | 위 | 펜 0.3, 칩 0.35 | 펜 3, 톡 |
| 8.2–8.45 | 푸시스루(시트 종이 → 전체, power3.in 0.25). 엔드 미리 완성 | — | | 휘시 |
| 8.45–10.3 | **엔드 박자 1**: `PERPLINE` + 헤드 DM Serif 100 "Let the link" / "*fill the box.*"(블루). y 640–980 채워진 칸 카드 조각 + 혜택 칩 `40–60%`(+3°)이 8.6–9.1 아래에서 들어옴 | 위 | expo.out 0.5 | 엔드 화음 |
| 10.3–16.0 | **엔드 박자 2**: 10.3 블랙 CTA "Sign up via perpline.tech →"(Jost 600 46, y 1060–1180, 자리 비워 둠) / 10.8 고지 30px y 1230–1450: "Rebates of 40–60% of trading fees, by exchange, paid in USDT by Perpline. New accounts only; don't open duplicate accounts. Check the code is in before you tap Create. Affiliate links. Futures are high risk. Not financial advice. Not for KR / US residents." / 12.4 CTA 눌림 / 13.2부터 화살표 미세 이동 / 카메라 1.0→1.015 | 위 | 페이드+상승 0.4 | 클릭 |

체크: 0프레임 = 완성 헤드 + 원 그려진 빈 칸 + '이 칸 = 수수료 리베이트' 주석 + 움직이는 커서 / 1.0 잠김(+ NO REBATE), 2.1 채워짐, 2.7 40–60% 착지 / 헤드는 'usually'로 증거("Usually, no.")와 일치 / 기울기는 칩 하나, 손그림 원 3개 / 금지 항목 없음 / 정지 2초 이하(홀드 1.6초).

## v1 (CD 6.0, 참고용)

| 시간 | 화면 | 카피(영어) | 모션 | 사운드 |
|---|---|---|---|---|
| 0.0 | 종이 풀블리드. y 262 `PERPLINE`(Jost 500 46, 자간 .3em). 헤드 DM Serif 96 잉크 2줄 y 320–530 "The one box" / "*you can't fill in later.*"(이탤릭 클라인 블루) — **0프레임 완성**. 흰 폼 카드 x 70–930 y 620–1400(라운드 18, 깊은 그림자, −1° 기울기): 모노 24 `EXAMPLE SIGN-UP` / 필드 3개(라벨 Jost 30 muted, 입력칸 높이 104, 값 Jost 40): Email `you@mail.com` · Password `••••••••••` · **Referral code (optional)** 빈 칸 + 깜빡이는 캐럿, 이 칸 둘레에 **이미 그려진 클라인 블루 손그림 원** / 블랙 버튼 `Create account`(폭 760, 높이 112). 커서(일반 화살표, 흰 바탕 검은 테두리 56px)가 버튼 왼쪽 위 (300,1180)에서 이동 중 | 위 | 0.0부터 카메라 1.0→1.03 연속 푸시. 커서 (300,1180)→(560,1330) power2.inOut 0.95초 | 룸톤, 캐럿 틱 |
| 0.5 | 커서 이동 중간, 캐럿 깜빡(0.53 주기) | — | | |
| 1.0 | 클릭: 버튼 0.96 눌림(0.12) + 커서 0.9 | — | power2.out | 클릭 |
| 1.15 | **결정적 순간: 칸이 잠김**. Referral 칸 바탕이 회색 대각 해치로 덮이며(왼→오 clip 0.2초) 값 자리에 `— none —`(Jost 40 #8E8378), 칸 오른쪽 자물쇠 아이콘(SVG 48px) 닫힘, 손그림 원 색이 블루→다운 레드. 칸 위 오른쪽에 스탬프 모노 26 `FIXED AT SIGN-UP`(레드 테두리, −4°) 0.15초 착지 | — | 해치 power3.out 0.2 / 스탬프 scale 1.3→1 power2.in 0.15 | 자물쇠 '철컥'(저음 톡 + 금속 틱), 스탬프 톡 |
| 1.5 | 홀드(잠긴 칸 읽힘). 카드 아래 y 1440 줄 Jost 500 42 잉크 "Skip it, and most exchanges never reopen it." 1.45–1.8 페이드+8px | 위 | expo.out 0.35 | 틱 |
| 2.0 | 홀드 | — | 카메라 연속 | |
| 2.4–2.65 | **갈림길 B**: 잠긴 카드가 왼쪽으로 밀려 나가며(−1100px, power3.in 0.25) 같은 자리로 **두 번째 폼 카드**가 오른쪽에서 들어옴(0.05초 겹침, power3.out 0.3). 카드 위 모노 24 `EXAMPLE SIGN-UP · VIA A PERPLINE LINK`. 같은 프레임(2.5)에 헤드 둘째 줄만 교체: "The one box" / "*we fill in first.*"(블루) — 첫 줄은 고정 | 위 | 헤드 교체 0.12초 크로스(위로 12px) | 휘시 |
| 2.75 | 두 번째 카드 Referral 칸 **이미 채워짐**: 클라인 블루 옅은 바탕(#E9EBF7) + 값 Jost 500 38 블루 "Filled by your Perpline link" + 체크 원(블루). 손그림 원 블루 | — | 체크 그리기 0.2 | 딩 |
| 3.0–3.25 | 커서 버튼으로(짧게, 0.25) → 3.3 클릭 0.96 | — | | 클릭 |
| 3.35–3.7 | 버튼에서 **혜택 칩**이 위로 솟아 카드 오른쪽 위에 +3° 놓임(카드 밖으로 돌출, y 560–760, x 520–930): 모노 22 `PERPLINE REBATE` / DM Serif 96 블루 `40–60%` / 모노 22 `OF YOUR FEES BACK · USDT · EVERY MONDAY`. 아래 줄 교체: "Open the account through Perpline." | 위 | expo.out 0.35, 착지 그림자 | 착지 톡 + 반짝 2음 |
| 4.0–4.5 | 홀드(혜택 완독 — 3.7초에 상품 이해) | — | 카메라 연속 | |
| 4.85–5.1 | 카드·칩 위로 퇴장(power3.in 0.25), 0.2초 겹쳐 **실제 페이지 표 시트**가 아래에서(power3.out 0.4). 시트 위 모노 28 `THE REAL PAGE · PERPLINE.TECH` y 268 | 위 | | 휘시 |
| 5.1–9.5 | 시트: 표 왼쪽 두 열(Exchange·Add later?) + 셋째 열 앞부분(시트 오른쪽 가장자리에서 종이색 그라디언트로 사라짐), 폭 870(x 60–930), 글자 34px 이상(배율 ≈2.05). **위→아래 연속 팬**(Binance 행 → Gate 행, 4.4초 power1.inOut). 이벤트 0.8초 간격(정수 초 회피): 5.6 OKX `No` 둘레 블루 손그림 원 / 6.4 BingX `No` 원 / 7.2 Bitget~Gate `No route described` 4행 왼쪽에 세로 괄호 선 / 8.1 시트 밖 오른쪽 위로 돌출된 콜아웃 칩(−3°, `PERPLINE NOTE` 라벨) 페이지 원문 "Usually, no."(DM Serif 110) | 위 | 펜 0.3씩, 칩 expo.out 0.35 | 펜 3, 칩 톡 |
| 9.4–9.65 | 푸시스루: 시트 종이가 화면 전체로(clip-path inset, power3.in 0.25). 엔드는 번짐 전에 완성 | — | | 휘시 |
| 9.65–11.5 | **엔드 박자 1(약속)**: 종이. y 262 `PERPLINE` + 헤드 DM Serif 100 "Fill the box" / "*before you sign up.*"(블루) y 320–530. 가운데 y 640–980 **두 번째 카드의 채워진 칸**(흰 카드 조각, 라벨 Referral code + "Filled by your Perpline link ✓") + 혜택 칩 `40–60%`이 9.8–10.3 아래에서 들어와 +3° 놓임 | 위 | expo.out 0.5 | 엔드 화음, 착지 톡 |
| 11.5–16.0 | **엔드 박자 2(행동)**: 11.5 블랙 CTA "Sign up with the code in →"(Jost 600 46) + `perpline.tech`(y 1060–1240, 자리는 처음부터 비워 둠) / 12.0 고지 32px 3줄 y 1300–1500 "Rebates of 40–60% of trading fees, paid in USDT by Perpline. Affiliate links. Futures are high risk. Not financial advice. Not for KR / US residents." / 13.4 CTA 눌림 / 14.2부터 화살표 미세 이동 / 카메라 1.0→1.015 | 위 | 페이드+상승 0.4 | 클릭 |

체크: 0프레임 = 완성된 헤드 + 밝은 흰 카드 + 원 그려진 빈 칸 + 움직이는 커서(행동 한가운데) / 1.15 잠김, 2.75 채워짐, 3.7 혜택 완독(3초대) / 무음 이해(잠김=회색 해치+자물쇠+스탬프, 채워짐=블루+체크) / 고지 4초 / 금지: 수익 보장·투자 권유 없음, 판매가 없음, 실존 로고 없음(거래소 이름은 페이지 캡처 글자만), 한국 대상 문구 없음 / 정지 2초 이하.
