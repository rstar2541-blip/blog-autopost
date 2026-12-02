# blog-autopost

4개 블로그 주제의 **월별 키워드 캘린더(주제당 100개, 총 400개)** 와, 캘린더를 따라 매일 **글 초안을 자동으로 만들어 주는 도구**입니다.

| 주제 | 파일 | 키워드 | 수익 연결 |
|---|---|---|---|
| 육묘장 사장이 알려주는 모종·텃밭 | `keywords/01_seedling_garden.csv` | 100 | 쿠팡 파트너스(상토·비료·모종), 애드포스트 |
| 마당·전원주택 조경 가이드 | `keywords/02_landscaping.csv` | 100 | **시공 문의(본업)**, 쿠팡, 애드센스 |
| 여성 대표의 관급공사·여성기업 실전기 | `keywords/03_women_biz_public.csv` | 100 | 세무·금융 계열 고단가 광고 |
| BMW 오너의 실사용 관리 기록 | `keywords/04_bmw.csv` | 100 | 보험·리스 고단가 광고, 차량용품 |

캘린더는 **11월부터 시작해 1년(12개월)** 을 돌고, 해마다 같은 달에 다시 쓸 수 있습니다. 검색 성수기보다 1~2달 **먼저 발행**하도록 배치했습니다. 예를 들어 "고추 모종 심는 시기"는 검색이 5월에 가장 많아서 4월에 발행하도록 넣었습니다.

## 키워드 캘린더 보는 법

CSV 파일은 엑셀이나 구글 시트에서 바로 열립니다. GitHub에서 열어도 표로 보입니다.

| 열 | 뜻 |
|---|---|
| `id` | 키워드 번호 (SG=모종, LS=조경, WB=여성기업, BM=BMW) |
| `month`, `week` | 발행할 달과 주차 (1~4주) |
| `keyword` / `title` | 핵심 검색어 / 제목 아이디어 |
| `intent` | 검색 의도: 정보·문제해결·비교·구매·비용·경험 (초안 구조가 달라짐) |
| `peak_month` | 검색이 가장 많은 달 |
| `priority` | A(꼭 쓸 것) / B / C |
| `monetize` | 수익 연결 (`쿠팡:상품`이면 쿠팡 파트너스 고지 문구가 자동으로 붙음) |
| `status` | `todo`(예정) → `draft`(초안) → `published`(발행), `skip`(건너뜀) |
| `memo` | **내 경험 메모.** 여기에 쓴 내용이 초안에 들어갑니다. 예: "작년 4월 20일 심었다가 냉해, 사진 있음" |
| `post_url` | 발행한 글 주소 |

키워드는 자유롭게 고치거나 줄을 추가해도 됩니다. 엑셀에서 저장할 때는 **CSV UTF-8** 형식을 선택하세요.

`{지역}`이 들어간 키워드(조경 4개)는 `config.toml`의 `region`에 적은 지역명으로 바뀝니다.

## 꼬몽맘 글공방 (웹페이지)

설치 없이 claude.ai에서 바로 쓰는 글쓰기 페이지입니다: https://claude.ai/artifact/6SZZYZM1PqBtnv9g6QGURs

1. 왼쪽 **키워드 캘린더**에서 글감을 고릅니다. "이번 주까지 쓸 글"이 맨 위에 나옵니다. 캘린더에 없는 글은 [+ 직접 쓰기]로 추가합니다.
2. **경험 메모**에 직접 겪은 일, 숫자, 사진 목록을 적습니다. 메모에 적은 내용만 경험으로 들어갑니다.
3. 화자(꼬몽맘/꼬몽할배)를 고르고 **[초안 쓰기]**를 누르면 Claude가 문체 가이드대로 초안을 씁니다.
4. 색깔 표시(사진·경험·확인)를 [직접 고치기]에서 채우거나, **[본문 복사하기]** 후 네이버 에디터에서 채웁니다.
5. 발행한 뒤 글 주소를 넣고 **[발행 완료로 표시]**를 누릅니다.

- Claude는 claude.ai 계정으로 호출되므로 API 키가 필요 없습니다. 처음 한 번은 사용 허락을 묻습니다.
- 메모, 상태, 초안은 페이지 저장소에 보관되어 휴대폰과 PC에서 같이 보입니다. 페이지를 다른 사람과 공유해도 편집 권한이 없으면 내 메모와 초안은 보이지 않습니다.
- 키워드 CSV나 `style/` 문체 가이드를 고친 뒤에는 아래 명령으로 `web/blog-writer.html`을 다시 만들고, Claude에게 "글공방 다시 올려 줘"라고 하면 같은 주소로 갱신됩니다.

  ```bash
  python -m blog_autopost build-web
  ```

## 카쏘 글공방 (efgm3 'so의 정보 차고')

같은 도구로 만든 카쏘 블로그용 글쓰기 페이지입니다: https://claude.ai/artifact/3ugrke3uD7pPV13jnVo4QD

설정은 `config_carso.toml` 하나에 따로 있고, 모든 명령에 `--config config_carso.toml`을 붙이면 카쏘 쪽으로 동작합니다.

| 주제 | 파일 | 키워드 | 기본 화자 |
|---|---|---|---|
| BMW 관리·유지비 | `keywords/04_bmw.csv` (꼬몽맘 글공방과 같은 파일) | 100 | 카쏘 |
| 차량 제원·리뷰 | `keywords/carso/01_car_review.csv` (CR) | 100 | 정보형 |
| 생활 꿀팁 | `keywords/carso/02_life_tips.csv` (LT) | 100 | 카쏘 |
| 혜택·지원금 | `keywords/carso/03_benefits.csv` (BF) | 100 | 정보형 |

- 화자 **카쏘**는 해요체·짧은 줄·가운데 정렬(`style/voice_carso.md`), **정보형**은 합니다체·인사말 없음·왼쪽 정렬(`style/voice_carso_info.md`)입니다. 분석 내용은 `style/carso.md`.
- 키워드를 고르면 그 주제의 기본 화자로 바뀌고, 버튼으로 언제든 바꿀 수 있습니다.
- 검색 추이는 `keywords/carso/trends.csv`에 따로 저장되고, 기준 검색어는 꼬몽맘 글공방과 같은 '텃밭'이라 두 블로그의 검색 지수를 나란히 비교할 수 있습니다.

```bash
python -m blog_autopost --config config_carso.toml trends update
```

```bash
python -m blog_autopost --config config_carso.toml build-web
```

다른 블로그용 글공방을 더 만들려면 `config_carso.toml`을 복사해 `[site]`(이름, 블로그 아이디, 색, 화자)와 주제를 바꾸면 됩니다.

## 카쏘 이슈 글공방 (실시간 이슈 전용)

'so의 정보 차고' 실시간 이슈 카테고리용 글감·제목 생성기입니다: https://claude.ai/artifact/TnywzTCcdqVcCThLNbpTEL
파일은 `web/carso-issue-workshop.html` 하나이고, 빌드 없이 그대로 올립니다.

1. **글감 넣기**: 분야(실시간 이슈·건강·스포츠·레저·자동차·IT·컴퓨터·생활·노하우·경제·비즈니스)를 고르고 키워드를 붙여넣습니다. 크리에이터 어드바이저 › 트렌드 › 메인 유입 트렌드 목록을 통째로 붙여도 순위와 증감 숫자는 빠집니다.
2. **제목 9개**: 숫자·결과형, 호기심 지시어형, 손실 회피·행동 촉구형을 3개씩 조합합니다. 키워드는 작은따옴표로 강조하고 물음표는 쓰지 않습니다. [다른 조합]으로 다시 섞고, [Claude로 제목 뽑기]로 새로 씁니다.
3. **글감 세트**: 고른 제목에 맞춰 카쏘 1인칭 가상 경험 메모, 목차(도입·핵심 정보 3단·마무리), 실사풍 이미지 프롬프트 3장, 해시태그 8개를 만들고 블록별·전체 복사를 지원합니다. [Claude로 채우기]를 누르면 Claude가 다시 씁니다.
4. **발행 완료 체크리스트**: [발행 완료로 저장]하면 날짜별로 쌓이고, 같은 키워드를 다시 넣으면 막아 줍니다(비슷한 키워드는 경고). 최근 30일 막대, 기간·날짜·분야·검색으로 거릅니다.

- 경험 메모는 **가상 메모**입니다. [확인 필요]·[경험 추가] 표시를 실제로 확인한 내용으로 바꾼 뒤 발행하세요.
- Claude 기능은 내 claude.ai 사용량을 쓰고, 처음 한 번 사용 허락을 묻습니다. 이슈의 최신 사실은 모르므로 날짜·금액·대상은 [확인 필요]로 남깁니다.
- 글감과 발행 기록은 페이지 저장소에 보관되어 PC와 휴대폰에서 같이 보이고, 소유자·편집자만 읽고 쓸 수 있습니다.

## 네이버 데이터랩으로 글감 고르기

네이버 검색어 트렌드 API로 캘린더 키워드의 실제 검색 추이를 받아 옵니다. 이 API는 2026년부터 **NAVER API HUB**(네이버 클라우드 콘솔)에서 발급한 앱 키로 씁니다. `.env`에 그 앱의 `NAVER_CLIENT_ID`(X-NCP-APIGW-API-KEY-ID), `NAVER_CLIENT_SECRET`(X-NCP-APIGW-API-KEY)을 적어 두세요. 예전 네이버 개발자센터 키라면 `config.toml`의 `[datalab] provider = "developers"`로 바꿉니다.

```bash
python -m blog_autopost trends update
```

- 키워드 401개의 최근 3년 월별 추이를 받아 `keywords/trends.csv`에 저장합니다. 4개씩 묶어 약 100번 호출합니다.
- 데이터랩은 검색이 적은 긴 문구에는 수치를 주지 않습니다(2026년 11월 조회: 401개 중 288개). 그런 글은 경쟁이 적은 롱테일이라 써도 좋고, 성수기는 `trends compare`로 더 짧은 대표 검색어를 확인하세요.
- 화면에 세 가지를 보여 줍니다.
  - **지금 쓰면 좋은 글감**: 다음 두 달 동안 검색이 많을 키워드
  - **검색이 거의 없는 키워드**: 다른 표현으로 바꿀 후보
  - **성수기 예상이 실제와 다른 키워드**
- `--apply-peaks`를 붙이면, 계절성이 뚜렷한 키워드에 한해 캘린더의 "검색 성수기" 칸을 실제 데이터로 바꿉니다.

데이터랩은 검색 횟수가 아니라 상대 비율만 줍니다. 그래서 모든 요청에 기준 검색어(기본 "텃밭")를 함께 넣고, **기준 검색어의 1년 평균 = 100**으로 환산합니다. "검색 지수 50"은 "텃밭"의 절반쯤 검색된다는 뜻입니다. 기준 검색어는 `config.toml`의 `[datalab] anchor`에서 바꿀 수 있습니다.

후보 검색어끼리 바로 비교할 때는 아래처럼 실행합니다. 쉼표로 묶은 검색어는 한 그룹으로 합산합니다.

```bash
python -m blog_autopost trends compare "고추모종" "고추 모종 심는 시기" "고추모종 가격,고추모종 파는곳"
```

`trends update` 뒤에 `build-web`을 실행하면 글공방 페이지에 "지금 쓰면 좋은 글감" 목록과 키워드별 월별 검색 막대가 나타납니다. GitHub에서 매달 자동으로 갱신하려면 `.github/workflows/trends.yml`을 쓰세요.

## 내 문체 (꼬몽맘 스타일)

`style/` 폴더에 네이버 블로그 [samil5240](https://blog.naver.com/samil5240)의 글 118편을 전부 읽고 정리한 문체 분석이 있습니다.

- `style/README.md`: 분석 리포트. 두 화자(꼬몽맘, 꼬몽할배), 형식·말투·글 구조, 반응 좋았던 글, 주제별 적용법
- `style/voice_kkomongmom.md`, `style/voice_kkomong_grandpa.md`: 초안을 쓸 때 Claude에게 그대로 전달되는 목소리 규칙

`config.toml`에서 주제마다 `voice`로 어떤 목소리를 쓸지 고르고, `[render] align = "center"`로 블로그처럼 가운데 정렬된 초안을 만듭니다. 글을 더 쓴 뒤 문체를 다시 분석하려면 아래 명령을 실행하세요.

```bash
python -m blog_autopost analyze-blog samil5240
```

## 처음 설정 (한 번만)

Python 3.11 이상이 필요합니다.

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

그다음 `config.toml`을 열어 `region`(지역명)과 주제별 `persona`(나를 소개하는 문장)를 내 상황에 맞게 고치세요. 초안의 목소리가 여기서 정해집니다.

## 매일 쓰는 법

```bash
python -m blog_autopost daily
```

캘린더에서 **이번 주까지 예정된 키워드**를 주제마다 1개씩 골라 초안을 만듭니다. 지난달에 못 쓴 글은 검색 시즌이 아직 남은 것만 이어서 고릅니다. 초안은 `drafts/<주제>/` 폴더에 두 파일로 저장됩니다.

- `.html`: 브라우저로 열어 **[본문 복사하기]** 를 누른 뒤 네이버 블로그 에디터에 붙여넣으세요.
- `.md`: 원문 기록용이자 워드프레스 발행용입니다.

초안에는 색깔로 표시된 자리가 있습니다. **발행 전에 모두 채우거나 지우세요.**

| 표시 | 할 일 |
|---|---|
| 📷 사진 | 직접 찍은 사진 넣기 |
| ✍️ 경험 추가 | 내 경험 쓰기 (검색 상위 노출의 핵심) |
| ⚠️ 확인 필요 | 가격·제도·날짜를 확인해서 쓰기 |
| 🔗 제휴 | 쿠팡 파트너스 링크 넣기 |

발행한 뒤에는 완료로 표시합니다.

```bash
python -m blog_autopost done SG-098 --url https://blog.naver.com/내아이디/글번호
```

### 그 밖의 명령

| 명령 | 하는 일 |
|---|---|
| `python -m blog_autopost list` | 이번 달 키워드 보기 (`--topic seedling`, `--month 4`) |
| `python -m blog_autopost stats` | 주제별 예정/초안/발행 개수 |
| `python -m blog_autopost next --topic bmw -n 3` | 시간이 남을 때 다음 키워드 3개를 미리 초안으로 |
| `python -m blog_autopost next --id WB-002` | 특정 키워드로 초안 만들기 |
| `python -m blog_autopost skip LS-055` | 이 키워드 건너뛰기 |
| `python -m blog_autopost calendar` | 1년 캘린더를 `calendar.html`로 만들기 |

주제 키: `seedling`(모종·텃밭), `landscaping`(조경), `women_biz`(여성기업·관급), `bmw`

## 초안 방식 두 가지

| 방식 | 설정 | 결과 | 비용 |
|---|---|---|---|
| `template` (기본) | 설정 없음 | 소제목·사진 자리·경험 자리·FAQ 뼈대. 내용은 직접 씀 | 무료 |
| `claude` | API 키 필요 | Claude가 2,000~3,000자 초안을 씀. 경험과 확인이 필요한 곳은 표시만 남김 | 사용량만큼 |

Claude 방식을 쓰려면 [Claude Console](https://platform.claude.com)에서 API 키를 발급받으세요. `.env.example`을 `.env`로 복사해 `ANTHROPIC_API_KEY`를 적고, `config.toml`의 `engine`을 `"claude"`로 바꾸면 됩니다. 한 번만 써 보려면 `--engine claude`를 붙여도 됩니다.

Claude 초안도 **반드시 검토 후 발행**하세요. 프롬프트에서 경험담이나 수치를 지어내지 말라고 지시해 두었지만, 사실 확인과 실제 사진·경험 추가는 사람이 해야 합니다. 검색엔진은 직접 겪은 내용이 담긴 글을 우대하고, 검토 없이 찍어낸 글은 노출이 떨어질 수 있습니다.

## 블로그 플랫폼별 발행

- **네이버 블로그:** 공식 글쓰기 API가 없어 자동 업로드는 하지 않습니다. `.html` 초안을 복사해 붙여넣으세요. 자동화 프로그램으로 네이버에 올리면 계정 제재 위험이 있습니다.
- **워드프레스:** 임시글로 자동 업로드할 수 있습니다.
  1. 워드프레스 관리자 > 사용자 > 프로필 > **응용 프로그램 비밀번호**를 발급합니다.
  2. `config.toml`의 해당 주제를 `platform = "wordpress"`, `wp_env_prefix = "WP_BMW"`처럼 바꿉니다.
  3. `.env`에 `WP_BMW_URL`, `WP_BMW_USER`, `WP_BMW_APP_PASSWORD`를 적습니다.
  4. `daily --upload`를 실행하면 초안이 워드프레스 **임시글**로 올라갑니다. 검토한 `.md`를 발행하려면 아래 명령을 씁니다.

     ```bash
     python -m blog_autopost publish drafts/bmw/파일이름.md --status publish
     ```

     채우지 않은 표시가 남아 있으면 발행을 멈춥니다. 예약 발행은 `--status future --date 2026-11-10T07:00:00`처럼 씁니다.

## GitHub에서 매일 자동 실행 (선택)

`.github/workflows/daily-drafts.yml`이 들어 있습니다. 처음에는 수동 실행만 켜져 있습니다.

1. 저장소 Settings > Secrets and variables > Actions에 `ANTHROPIC_API_KEY`를 등록합니다. 등록하지 않으면 무료 뼈대 초안을 만듭니다. 워드프레스를 쓴다면 `WP_BMW_*`도 등록합니다.
2. Actions > daily-drafts > Run workflow로 한 번 실행해 봅니다.
3. 매일 자동으로 돌리려면 워크플로 파일의 `schedule` 두 줄에서 주석(`#`)을 지웁니다. 매일 오전 6시 17분(한국 시간)에 실행됩니다.

## 개발

```bash
pip install -r requirements-dev.txt
```

```bash
python -m pytest
```
