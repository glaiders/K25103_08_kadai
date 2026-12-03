from flask import Flask, request, render_template
import random  # ランダムデータ作成のためのライブラリ
from datetime import datetime  # ファイル先頭のimport群に追加してください

app = Flask(__name__)


# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():
    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # <input type="checkbox" id="is_entertainment" name="is_entertainment" value="on">
    is_entertainment = bool(request.form.get("is_entertainment"))

    if is_entertainment:
        # 接待モードON：未選択（後出し）の場合はグーを出したことにする
        if hand is None:
            hand = "rock"

        # プレイヤーの手に対して必ず負ける手をCPUに設定する
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"
        else:
            cpu = "scissor"
    else:
        # 通常モード：リストの中からランダムに選ぶ
        cpu = random.choice(["rock", "scissor", "paper"])

    # 勝利判定フラグの初期化
    is_win = False

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

# 4. 占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday_str = request.form.get("birthday", "").strip()

    # 最初に変数を初期化しておく（UnboundLocalError防止）
    uranai_rank = 1
    result_message = "入力不備で占えませんでした"
    is_valid = True
    birth_int = 0

    # 入力不備チェック
    if not name or not birthday_str:
        is_valid = False
    else:
        try:
            birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
            birth_int = int(birth_date.strftime("%Y%m%d"))
        except ValueError:
            is_valid = False

    # 入力が正しい場合のみ計算を実行して上書きする
    if is_valid:
        today_int = int(datetime.now().strftime("%Y%m%d"))
        results_table = [5, 1, 3, 2, 4]
        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        uranai_rank = results_table[index]

        messages = {
            5: "大吉！運が巡ってくるいい一日になるでしょう。宝くじを買ってみたら当たるかも。",
            4: "中吉！ぼちぼちいい一日になるでしょう。何かラッキーなことが起きたり起きなかったりするかも。",
            3: "吉！普通の平穏な一日になるでしょう。普通に過ごしておくが吉。",
            2: "小吉！なんとも言えない一日になるでしょう。行動するときは慎重に。",
            1: "末吉！まあ、そんなときもあります。休むが吉。"
        }
        result_message = messages[uranai_rank]

    display_name = name if name else "ゲスト"

    return render_template('uranai_play.html',
                           name=display_name,
                           uranai_rank=uranai_rank,
                           result_message=result_message)

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)