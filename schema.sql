CREATE TABLE IF NOT EXISTS stations (
    id INTEGER PRIMARY KEY,
    callsign TEXT,
    heard_text TEXT,
    last_seen DATETIME DEFAULT CURRENT_TIMESTAMP
);
