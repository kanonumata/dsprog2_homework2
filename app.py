import sqlite3
import requests
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)
DB_NAME = "weather.db"

def init_db():
    """データベースの初期化"""
    with sqlite3.connect(DB_NAME) as conn:
        with open('schema.sql', 'r') as f:
            conn.executescript(f.read())

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/weather/<code>')
def get_weather(code):
    # 1. まずDBにデータがあるか確認（オプションの過去閲覧用）
    # 2. 気象庁APIから最新データを取得
    url = f"https://www.jma.go.jp/bosai/forecast/data/forecast/{code}.json"
    response = requests.get(url)
    data = response.json()

    report_time = data[0]['reportDatetime']
    time_series = data[0]['timeSeries'][0]
    area_name = time_series['areas'][0]['area']['name']
    
    # 3. DBに保存（取得したデータをDBへ移行）
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        # エリア保存
        cur.execute("INSERT OR IGNORE INTO areas (code, name) VALUES (?, ?)", (code, area_name))
        
        # 予報保存
        weathers = time_series['areas'][0]['weathers']
        dates = time_series['timeDefines']
        for i in range(len(weathers)):
            cur.execute("""
                INSERT OR REPLACE INTO forecasts (area_code, report_datetime, target_date, weather_text)
                VALUES (?, ?, ?, ?)
            """, (code, report_time, dates[i], weathers[i]))
        conn.commit()

    return jsonify(data)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)