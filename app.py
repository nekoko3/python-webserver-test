from flask import Flask, request
import datetime
import pytz
import random

# Flaskインスタンスをappで作成
app = Flask(__name__)

# Hello API
@app.route('/', methods=['GET'])
def hello(): 
    return 'Hello API!!'


# 現在時刻を返す
@app.route('/time', methods=['GET'])
def get_time():
    tz = pytz.timezone('Asia/Tokyo')
    dt_now = datetime.datetime.now(tz)
    time_str = dt_now.strftime('%Y年%m月%d日 %H時%M分%S秒')
    return f"現在時刻は{time_str}です"


# 入力した日付から曜日を算出
@app.route('/date', methods=['POST'])
def get_week():
    week = ['月曜日', '火曜日', '水曜日', '木曜日', '金曜日', '土曜日', '日曜日']
    days = request.form.get('days')

    date = datetime.datetime.strptime(days, '%Y-%m-%d')
    weekday = date.weekday()
    return f'{days}は{week[weekday]}です'


# リストからランダムに値を返す
@app.route('/aphorism')
def get_aphorism():
    aphorism_words = ['Done is better than perfect.',
                      'Stay hungry, stay foolish',
                      'We are What We Choose',
                      'Our greatest weakness lies in giving up.\
                      The most certain way to succeed is always \
                      to try just one more time.']
    
    aphorism = random.choice(aphorism_words)
    return aphorism


@app.route('/fortune')
def get_fortune():
    fortune_list = ['大吉', '中吉', '小吉']
    fortune = random.choice(fortune_list)

    if fortune == '大吉':
        return f'おめでとう!!!{fortune}です!!今日は最高な1日になりますよ!'
    else:
        return f'今日の運勢は{fortune}です!頑張りましょう!'

@app.route('/message', methods=['POST'])
def get_message():

    name = request.form.get("name")
    return f"{name}さん、お疲れ様です！"

@app.route('/login', methods=['POST'])
def login():
    # リクエストをJSONで受け取る場合
    req = request.get_json(force=True)
    username = req.get("username", None)
    password = req.get("password", None)
    return f"username: {username}, password: {password}"




if __name__ == "__main__":
    app.run(host="0.0.0.0")
