import json
import re
from pathlib import Path

from blog_autopost.config import load_config
from blog_autopost.webapp import PLACEHOLDER, build_data, build_web, render_page

ROOT = Path(__file__).resolve().parents[1]


def test_build_data_shape():
    data = build_data(load_config(ROOT / "config.toml"))
    assert [t["label"] for t in data["topics"]] == ["모종·텃밭", "조경", "여성기업·관급", "실시간 이슈"]
    assert len(data["keywords"]) >= 400
    ids = [r[0] for r in data["keywords"]]
    assert len(ids) == len(set(ids))
    assert all(len(r) == 12 for r in data["keywords"])
    assert not any("{지역}" in r[5] or "{지역}" in r[6] for r in data["keywords"])
    voices = {v["key"]: v for v in data["voices"]}
    assert list(voices) == ["kkomongmom", "grandpa"]  # 첫 번째가 기본 화자
    assert voices["kkomongmom"]["text"].startswith("# 꼬몽맘 목소리")
    assert voices["kkomongmom"]["greeting"] == "안녕하세요! 꼬몽맘입니다."
    assert voices["kkomongmom"]["center"] is True
    assert voices["grandpa"]["text"].startswith("# 꼬몽할배 목소리")
    assert voices["grandpa"]["greeting"] == "안녕하세요, 꼬몽할배입니다."
    assert voices["grandpa"]["center"] is False
    assert data["site"]["blogId"] == "samil5240"
    assert not any(r[1] == "issue" or r[0].startswith("BM-") for r in data["keywords"])


def test_kkomongmom_package_personas_issue():
    """꼬몽맘 글공방: 글 유형·제목 후보·발행 패키지, 화자에 붙은 프리셋, 이슈 종류가 켜져 있음."""
    site = build_data(load_config(ROOT / "config.toml"))["site"]
    pkg = site["package"]
    assert pkg["types"] == {"seedling": "mixed", "landscaping": "mixed", "women_biz": "search", "issue": "mixed"}
    assert (pkg["hashtags"], pkg["images"], pkg["dailyGoal"]) == (8, 3, 3)
    assert set(pkg["titles"]) == {"quote", "hooks", "home", "mixed", "search"}
    assert all("BMW" not in v for v in pkg["titles"].values())
    # CTA 규칙: 수익 연결 앞부분별. {지역} 은 [author] region 으로 채움
    assert set(pkg["cta"]) == {"쿠팡", "시공문의", "애드센스", "애드포스트"}
    assert "{지역}" not in pkg["cta"]["시공문의"] and "[문의:" in pkg["cta"]["시공문의"]
    assert "{상품}" in pkg["cta"]["쿠팡"]  # 상품은 화면에서 키워드마다 채움
    # 화자 프리셋: 꼬몽맘·꼬몽할배 화자에 하나씩
    personas = {p["key"]: p for p in site["personas"]}
    assert [p["label"] for p in site["personas"]] == ["꼬몽맘", "꼬몽할배"]
    assert personas["mom"]["voices"] == ["kkomongmom"] and personas["grandpa"]["voices"] == ["grandpa"]
    assert all(p["role"] and p["scenes"] and p["text"] for p in site["personas"])
    # 입찰 조건·법규·시공 수치는 화자와 상관없이 확인 표시
    assert all(w in site["factCheck"] for w in ("입찰", "법령", "시공 수치"))
    issue = site["issue"]
    assert issue["label"] == "실시간 이슈" and issue["memoLabel"] == "확인한 사실 (선택)"
    kinds = {k["key"]: k for k in issue["kinds"]}
    assert list(kinds) == ["bid", "fund", "weather", "trend"]
    assert (kinds["bid"]["topic"], kinds["bid"]["type"]) == ("women_biz", "search")
    assert kinds["weather"]["topic"] == "seedling" and kinds["trend"]["topic"] == ""
    assert all(k["hint"] and k["label"] for k in issue["kinds"])


def test_page_template_has_no_bmw_examples_for_kkomongmom():
    html = render_page(load_config(ROOT / "config.toml"))
    payload = re.search(r"const DATA = (\{.*?\});\n", html).group(1)
    assert "BMW" not in payload and "BM-0" not in payload


def test_build_web_embeds_data_safely(tmp_path):
    cfg = load_config(ROOT / "config.toml")
    out = build_web(cfg, out=tmp_path / "page.html")
    html = out.read_text(encoding="utf-8")
    assert PLACEHOLDER not in html
    assert html.startswith("<title>꼬몽맘 글공방</title>")
    assert "<h1>꼬몽맘 글공방</h1>" in html
    assert "__SITE_" not in html and "/*__THEME__*/" not in html
    assert "family=Gaegu:wght@700&" in html
    script = re.search(r"<script>([\s\S]*)</script>", html).group(1)
    assert "</script" not in script  # 데이터 속 문자열이 스크립트를 끊지 않음
    payload = re.search(r"const DATA = (\{.*?\});\n", script).group(1)
    data = json.loads(payload.replace("<\\/", "</"))
    assert len(data["keywords"]) >= 400


def test_committed_page_is_up_to_date():
    """web/blog-writer.html 은 build-web 결과와 같아야 함 (날짜 제외)."""
    cfg = load_config(ROOT / "config.toml")
    committed = cfg.web_out.read_text(encoding="utf-8")
    fresh = render_page(cfg)
    strip = lambda s: re.sub(r'"built":"[0-9-]+"', '"built":""', s)
    assert strip(committed) == strip(fresh), "python -m blog_autopost build-web 을 실행하세요"


def test_carso_site():
    cfg = load_config(ROOT / "config_carso.toml")
    data = build_data(cfg)
    assert data["site"]["name"] == "카쏘 글공방" and data["site"]["blogId"] == "efgm3"
    voices = {v["key"]: v for v in data["voices"]}
    assert list(voices) == ["carso", "info"]
    assert voices["carso"]["greeting"] == "안녕하세요! 카쏘입니다."
    assert voices["info"]["greeting"] == "" and voices["info"]["center"] is False
    # 주제마다 기본 화자: 관리·꿀팁은 카쏘, 제원·지원금은 정보형
    assert {t["key"]: t["voice"] for t in data["topics"]} == {
        "bmw": "carso", "car_review": "info", "life": "carso", "benefits": "info", "issue": "carso"}
    assert len(data["keywords"]) == 400
    assert cfg.trends_path == ROOT / "keywords" / "carso" / "trends.csv"


def test_carso_package_personas_issue():
    data = build_data(load_config(ROOT / "config_carso.toml"))
    site = data["site"]
    pkg = site["package"]
    assert pkg["font"] == "바른히피" and "바른히피" in pkg["fontCss"]
    assert (pkg["bodySize"], pkg["headingSize"], pkg["hashtags"], pkg["images"], pkg["dailyGoal"]) == (15, 19, 8, 3, 5)
    assert pkg["types"] == {"bmw": "mixed", "car_review": "search", "life": "home", "benefits": "search", "issue": "home"}
    personas = {p["key"]: p for p in site["personas"]}
    assert [p["label"] for p in site["personas"]] == ["BMW 오너", "생활·가전", "육아·가정", "혜택·절세"]
    assert personas["bmw"]["topics"] == ["bmw", "car_review"] and personas["family"]["topics"] == []
    assert all(p["text"] for p in site["personas"])
    # 실시간 이슈 글감은 CSV 없는 가상 주제로 들어감
    assert site["issue"]["label"] == "실시간 이슈" and site["issue"]["kinds"] == []  # 이슈 종류 없이 키워드만 붙여넣는 방식
    assert site["issue"]["inputLabel"].startswith("크리에이터 어드바이저")
    issue = data["topics"][-1]
    assert issue["key"] == "issue" and issue["issue"] is True and issue["label"] == "실시간 이슈"
    assert issue["persona"] and issue["audience"] and issue["disclaimer"]
    assert not any(r[1] == "issue" for r in data["keywords"])


def _carso_with(tmp_path, extra: str):
    """config_carso.toml 끝에 TOML 조각을 덧붙여 읽는다 (같은 표를 다시 쓰지 않도록 [site.*] 는 갈아끼움)."""
    import shutil

    src = (ROOT / "config_carso.toml").read_text(encoding="utf-8")
    for d in ("style", "keywords"):
        shutil.copytree(ROOT / d, tmp_path / d)
    head, _, rest = src.partition("# 발행 패키지")
    tail = rest[rest.index("[generator]"):]
    (tmp_path / "c.toml").write_text(head + extra + "\n" + tail, encoding="utf-8")
    return load_config(tmp_path / "c.toml")


def test_carso_extras_are_validated(tmp_path):
    import pytest

    ok = _carso_with(tmp_path, '[site.package]\npost_types = { life = "home" }\n')
    assert ok.site.package == {"post_types": {"life": "home"}} and ok.site.issue == {}
    kinds = _carso_with(tmp_path / "k", '[site.issue]\nlabel = "이슈"\npersona = "p"\naudience = "a"\n'
                        '[[site.issue.kinds]]\nkey = "b"\nlabel = "B"\nhint = "h"\ntopic = "life"\ntype = "home"\n')
    assert build_data(kinds)["site"]["issue"]["kinds"] == [
        {"key": "b", "label": "B", "hint": "h", "topic": "life", "type": "home", "example": ""}]
    bad = [
        '[site.package]\npost_types = { life = "viral" }\n',            # 없는 글 유형
        '[site.package]\npost_types = { issue = "home" }\n',            # [site.issue] 없이 issue 주제
        '[site.package]\nhashtags = -1\n',
        '[site.package]\nfonts = "x"\n',                                # 오타
        '[[site.personas]]\nkey = "a"\nlabel = "A"\ntext = "t"\n[[site.personas]]\nkey = "a"\nlabel = "B"\ntext = "t"\n',
        '[[site.personas]]\nkey = "a"\nlabel = "A"\ntext = "t"\ntopics = ["nope"]\n',
        '[site.issue]\nlabel = "이슈"\npersona = "p"\n',                 # audience 없음
        '[site.issue]\nlabel = "이슈"\npersona = "p"\naudience = "a"\nvoice = "nope"\n',
        '[site.issue]\nlabel = "이슈"\npersona = "p"\naudience = "a"\ncolour = "x"\n',      # 모르는 항목
        '[site.issue]\nlabel = "이슈"\npersona = "p"\naudience = "a"\n[[site.issue.kinds]]\nkey = "b"\nlabel = "B"\n',  # hint 없음
        '[site.issue]\nlabel = "이슈"\npersona = "p"\naudience = "a"\n[[site.issue.kinds]]\nkey = "b"\nlabel = "B"\nhint = "h"\ntopic = "nope"\n',
        '[site.issue]\nlabel = "이슈"\npersona = "p"\naudience = "a"\n[[site.issue.kinds]]\nkey = "b"\nlabel = "B"\nhint = "h"\ntype = "viral"\n',
        '[site.issue]\nlabel = "이슈"\npersona = "p"\naudience = "a"\n[[site.issue.kinds]]\nkey = "b"\nlabel = "B"\nhint = "h"\n'
        '[[site.issue.kinds]]\nkey = "b"\nlabel = "C"\nhint = "h"\n',                       # key 겹침
        '[site.package.cta]\n"쿠팡" = ""\n',
        '[site.package.titles]\nheadline = "x"\n',                                    # 모르는 제목 예시
        '[[site.personas]]\nkey = "a"\nlabel = "A"\ntext = "t"\nvoices = ["nope"]\n',
        '[[site.personas]]\nkey = "a"\nlabel = "A"\ntext = "t"\nmood = "x"\n',
    ]
    for i, extra in enumerate(bad):
        sub = tmp_path / str(i)
        sub.mkdir()
        with pytest.raises(ValueError):
            _carso_with(sub, extra)


def test_carso_page_has_its_own_name_and_colors(tmp_path):
    cfg = load_config(ROOT / "config_carso.toml")
    html = build_web(cfg, out=tmp_path / "carso.html").read_text(encoding="utf-8")
    assert html.startswith("<title>카쏘 글공방</title>")
    assert "꼬몽맘" not in html.split("<script>")[0]
    assert "family=Black+Han+Sans:wght@400&" in html
    assert "--leaf: #1f5fae;" in html and ':root[data-theme="dark"] {' in html


def test_committed_carso_page_is_up_to_date():
    cfg = load_config(ROOT / "config_carso.toml")
    strip = lambda s: re.sub(r'"built":"[0-9-]+"', '"built":""', s)
    assert strip(cfg.web_out.read_text(encoding="utf-8")) == strip(render_page(cfg)), \
        "python -m blog_autopost --config config_carso.toml build-web 을 실행하세요"


def test_bad_color_is_rejected(tmp_path):
    import pytest
    from blog_autopost.webapp import theme_css

    cfg = load_config(ROOT / "config_carso.toml")
    cfg.site.colors = {"leaf": "red; } body { display:none"}
    with pytest.raises(ValueError):
        theme_css(cfg)
