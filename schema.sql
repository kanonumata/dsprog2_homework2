-- エリアマスター
CREATE TABLE IF NOT EXISTS areas (
    code TEXT PRIMARY KEY,
    name TEXT NOT NULL
);

-- 天気予報データ
CREATE TABLE IF NOT EXISTS forecasts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    area_code TEXT,
    report_datetime TEXT, -- 発表時刻
    target_date TEXT,     -- 予報日
    weather_text TEXT,    -- 天気
    FOREIGN KEY (area_code) REFERENCES areas(code)
);