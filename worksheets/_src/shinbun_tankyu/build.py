"""ニュース探求のオンラインワークシートを作る。

    python3 worksheets/_src/shinbun_tankyu/build.py

data.json（各回の「書く活動」。もとは作成キットの make_web_ws.py の出力）・shiryo.json（各回の資料）・
template.html から、worksheets/shinbun_tankyu/index.html を作る。穴うめの図は worksheets/shinbun_tankyu/img/。
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "shinbun_tankyu" / "index.html"


def main():
    data = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    shiryo = json.loads((HERE / "shiryo.json").read_text(encoding="utf-8"))
    assert len(shiryo["komas"]) == len(data["komas"]), "資料の回数と、ワークシートの回数がちがう"
    page = (HERE / "template.html").read_text(encoding="utf-8")
    page = page.replace("__DATA__", json.dumps(data, ensure_ascii=False)).replace("__SHIRYO__", json.dumps(shiryo, ensure_ascii=False))
    OUT.write_text(page, encoding="utf-8")
    print("OK:", OUT)


if __name__ == "__main__":
    main()
