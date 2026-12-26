import json

from sufficit.extraction import Page, clean_text, save_jsonl


def test_clean_text_removes_bulletin_footer():
    text = "Article 3 - Conditions\nesr.gouv.fr BO n° 9 12\n"
    assert clean_text(text) == "Article 3 - Conditions"


def test_clean_text_keeps_regular_lines():
    text = "Le BO n° 9 précise les plafonds."
    assert clean_text(text) == text


def test_save_jsonl_writes_one_page_per_line(tmp_path):
    pages = [Page("doc.pdf", 1, "première page"), Page("doc.pdf", 2, "")]
    out = tmp_path / "out" / "doc.jsonl"

    save_jsonl(pages, out)

    lines = out.read_text(encoding="utf-8").splitlines()
    assert [json.loads(line) for line in lines] == [
        {"source": "doc.pdf", "page": 1, "text": "première page"},
        {"source": "doc.pdf", "page": 2, "text": ""},
    ]
