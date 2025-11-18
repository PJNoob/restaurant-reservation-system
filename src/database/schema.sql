CREATE TABLE IF NOT EXISTS restaurants (
                                           id INTEGER PRIMARY KEY,
                                           name TEXT NOT NULL,
                                           cuisine TEXT,
                                           location TEXT,
                                           address TEXT,
                                           phone TEXT,
                                           capacity INTEGER,
                                           price_range TEXT,
                                           rating REAL,
                                           amenities TEXT,
                                           operating_hours TEXT,
                                           description TEXT
);

CREATE TABLE IF NOT EXISTS reservations (
                                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                                            restaurant_id INTEGER NOT NULL,
                                            customer_name TEXT NOT NULL,
                                            customer_email TEXT,
                                            customer_phone TEXT,
                                            party_size INTEGER NOT NULL,
                                            reservation_date TEXT NOT NULL,
                                            reservation_time TEXT NOT NULL,
                                            special_requests TEXT,
                                            status TEXT DEFAULT 'confirmed',
                                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                                            FOREIGN KEY (restaurant_id) REFERENCES restaurants(id)
    );

CREATE TABLE IF NOT EXISTS availability_slots (
                                                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                  restaurant_id INTEGER NOT NULL,
                                                  date TEXT NOT NULL,
                                                  time_slot TEXT NOT NULL,
                                                  available_capacity INTEGER NOT NULL,
                                                  FOREIGN KEY (restaurant_id) REFERENCES restaurants(id)
    );

CREATE INDEX idx_reservations_date ON reservations(reservation_date);
CREATE INDEX idx_reservations_restaurant ON reservations(restaurant_id);
CREATE INDEX idx_availability ON availability_slots(restaurant_id, date, time_slot);
