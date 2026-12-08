import random

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

MENUS: dict[str, list[str]] = {
    "한식": ["김치찌개", "된장찌개", "비빔밥", "제육볶음", "불고기", "순두부찌개", "갈비탕", "냉면", "삼계탕", "부대찌개", "칼국수", "국밥"],
    "중식": ["짜장면", "짬뽕", "탕수육", "마파두부", "볶음밥", "마라탕", "양장피"],
    "일식": ["초밥", "돈카츠", "라멘", "우동", "규동", "소바", "오므라이스"],
    "양식": ["파스타", "피자", "햄버거", "스테이크", "리조또", "샐러드"],
    "분식": ["떡볶이", "김밥", "라볶이", "순대", "쫄면", "만두"],
    "기타": ["쌀국수", "팟타이", "커리", "타코", "샌드위치", "포케"],
}


@app.get("/")
def index():
    return render_template("index.html", categories=list(MENUS))


@app.get("/api/recommend")
def recommend():
    category = request.args.get("category", "전체")
    if category in MENUS:
        pool = [(category, m) for m in MENUS[category]]
    else:
        pool = [(c, m) for c, items in MENUS.items() for m in items]
    cat, menu = random.choice(pool)
    return jsonify(category=cat, menu=menu, candidates=[m for _, m in pool])


def main():
    app.run(debug=True, port=5000)


if __name__ == "__main__":
    main()
