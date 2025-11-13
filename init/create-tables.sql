CREATE TABLE IF NOT EXISTS sessions (
    session_id VARCHAR(100) PRIMARY KEY,
    client_id VARCHAR(100),
    visit_date DATE NOT NULL,
    visit_time TIME,
    visit_number INT,
    utm_source VARCHAR(100),
    utm_medium VARCHAR(50),
    utm_campaign VARCHAR(100),
    utm_adcontent VARCHAR(100),
    device_category VARCHAR(50),
    device_brand VARCHAR(50),
    device_screen_resolution VARCHAR(20),
    device_browser VARCHAR(50),
    geo_country VARCHAR(50),
    geo_city VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Таблица хитов (hits)
CREATE TABLE IF NOT EXISTS hits (
    hit_id INT AUTO_INCREMENT PRIMARY KEY,
    session_id VARCHAR(100) NOT NULL,
    hit_date DATE NOT NULL,
    hit_number INT NOT NULL,
    hit_type VARCHAR(50),
    hit_referer TEXT,
    hit_page_path TEXT,
    event_category VARCHAR(100),
    event_action VARCHAR(100),
    event_label VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (session_id) REFERENCES sessions(session_id) ON DELETE CASCADE
);
