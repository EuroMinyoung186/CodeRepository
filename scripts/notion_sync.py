"""BaekjoonHub로 올라온 문제(README.md)를 Notion 데이터베이스에 동기화합니다.

- 저장소의 모든 README.md를 읽고, Notion DB에 '링크'가 아직 없는 문제만 새로 추가합니다.
  (그래서 여러 번 실행해도 중복이 생기지 않고, 기존 문제도 한 번에 백필됩니다.)
- 환경변수: NOTION_TOKEN, NOTION_DATABASE_ID
- 로컬 확인용: python scripts/notion_sync.py --dry-run
"""
import os
import re
import sys
import glob
import json
import urllib.request

NOTION_VERSION = "2022-06-28"

# Notion DB 속성 이름 (DB 컬럼 이름과 정확히 같아야 함)
PROP_TITLE = "이름"
PROP_LINK = "링크"
PROP_TIER = "난이도"
PROP_DATE = "날짜"
PROP_TAGS = "알고리즘 분류"
PROP_SITE = "백준/프로그래머스/SWEA"

TIER_KO = {
    "Bronze": "브론즈", "Silver": "실버", "Gold": "골드",
    "Platinum": "플래티넘", "Diamond": "다이아몬드", "Ruby": "루비",
}
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}


def section(text, name):
    """'### 이름' 아래 첫 번째 내용 줄을 반환"""
    m = re.search(rf"^###\s*{name}\s*\n+(.+?)\s*$", text, re.M)
    return m.group(1).strip() if m else ""


def parse_readme(path):
    text = open(path, encoding="utf-8").read()
    head = re.search(r"^#\s*\[(\w+)\s+([IV]+)\]\s*(.+?)\s*-\s*(\d+)\s*$", text, re.M)
    if not head:
        return None
    tier, roman, title, num = head.groups()
    link = re.search(r"\((https?://(?:www\.)?acmicpc\.net/problem/\d+)\)", text)

    date_iso = None
    d = re.search(r"(\d{4})년\s*(\d{1,2})월\s*(\d{1,2})일\s*(\d{2}):(\d{2}):(\d{2})",
                  section(text, "제출 일자"))
    if d:
        y, mo, da, h, mi, s = d.groups()
        date_iso = f"{y}-{int(mo):02d}-{int(da):02d}T{h}:{mi}:{s}+09:00"

    tags = [t.strip() for t in section(text, "분류").split(",") if t.strip()]

    return {
        "title": f"{num}. {title}",
        "link": link.group(1) if link else f"https://www.acmicpc.net/problem/{num}",
        "tier": f"{TIER_KO.get(tier, tier)} {ROMAN.get(roman, roman)}",
        "date": date_iso,
        "tags": tags,
    }


def notion(method, url, token, body=None):
    req = urllib.request.Request(
        "https://api.notion.com/v1" + url,
        data=json.dumps(body).encode() if body is not None else None,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Notion API 오류 {e.code}: {e.read().decode()}")


def existing_links(db_id, token):
    links, cursor = set(), None
    while True:
        body = {"page_size": 100}
        if cursor:
            body["start_cursor"] = cursor
        res = notion("POST", f"/databases/{db_id}/query", token, body)
        for page in res["results"]:
            url = page["properties"].get(PROP_LINK, {}).get("url")
            if url:
                links.add(normalize(url))
        if not res.get("has_more"):
            return links
        cursor = res["next_cursor"]


def normalize(url):
    m = re.search(r"/problem/(\d+)", url)
    return m.group(1) if m else url


def to_properties(p):
    props = {
        PROP_TITLE: {"title": [{"text": {"content": p["title"]}}]},
        PROP_LINK: {"url": p["link"]},
        PROP_TIER: {"select": {"name": p["tier"]}},
        PROP_TAGS: {"multi_select": [{"name": t} for t in p["tags"]]},
        PROP_SITE: {"multi_select": [{"name": "백준"}]},
    }
    if p["date"]:
        props[PROP_DATE] = {"date": {"start": p["date"]}}
    return props


def main():
    dry = "--dry-run" in sys.argv
    problems = []
    for path in sorted(glob.glob("백준/**/README.md", recursive=True)):
        p = parse_readme(path)
        if p:
            problems.append(p)

    if dry:
        for p in problems:
            print(json.dumps(p, ensure_ascii=False))
        return

    token = os.environ["NOTION_TOKEN"]
    db_id = os.environ["NOTION_DATABASE_ID"]
    have = existing_links(db_id, token)

    added = 0
    for p in problems:
        if normalize(p["link"]) in have:
            continue
        notion("POST", "/pages", token,
               {"parent": {"database_id": db_id}, "properties": to_properties(p)})
        print("추가:", p["title"])
        added += 1
    print(f"완료: {added}개 추가, {len(problems) - added}개는 이미 있음")


if __name__ == "__main__":
    main()
