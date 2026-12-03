from datetime import datetime
from flask import Flask, request, render_template
import random

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/janken')
def janken():
    return render_template('janken_form.html')


@app.route('/janken/play', methods=["POST"])
def janken_play():

    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    hand = request.form.get("hand", None)

    is_settai = request.form.get("is_settai")

    if is_settai:
        if hand is None:
            hand = "rock"

        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        else:
            cpu = "rock"
    else:
        cpu = random.choice(["rock", "scissor", "paper"])

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

        is_win = result_message == "{}の勝ち".format(name)

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday", "")

    try:
        if not name or not birthday:
            raise ValueError

        today_int = int(datetime.now().strftime("%Y%m%d"))
        birth_date = datetime.strptime(birthday, "%Y-%m-%d")
        birth_int = int(birth_date.strftime("%Y%m%d"))

        results_table = [5, 1, 3, 2, 4]

        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        uranai_rank = results_table[index]

        messages = {
            5: "最高の一日になりそうです！",
            4: "新しいことに挑戦してみましょう。",
            3: "穏やかな一日を過ごせそうです。",
            2: "焦らず慎重に行動しましょう。",
            1: "今日はゆっくり休みましょう。"
        }

        message = messages[uranai_rank]

    except ValueError:
        uranai_rank = 1
        message = "入力不備で占えませんでした"

    return render_template(
        'uranai_play.html',
        name=name,
        uranai_rank=uranai_rank,
        message=message
    )

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)