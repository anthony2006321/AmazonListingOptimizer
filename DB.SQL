CREATE TABLE keywords (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    keyword TEXT
);

CREATE TABLE listings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    generated_description TEXT
);

