-- ============================================================
-- FoodGorilla — Relational Schema (Data Layer)
-- Implements the Database Schema Blueprint from the project doc.
-- Loaded automatically by the postgres container on first start.
-- ============================================================

-- Vendors table (referenced by the blueprint as the FK target of
-- Meals.vendor_id; supports Story 5 & Story 8)
CREATE TABLE vendors (
    vendor_id       SERIAL PRIMARY KEY,
    business_name   VARCHAR(120) NOT NULL,
    email           VARCHAR(255) NOT NULL UNIQUE,
    password_hash   VARCHAR(255) NOT NULL,
    created_at      TIMESTAMP NOT NULL DEFAULT NOW()
);

-- 1. Users table (Member 1's Profile & Member 4's Dashboard)
CREATE TABLE users (
    user_id          SERIAL PRIMARY KEY,
    username         VARCHAR(80)  NOT NULL UNIQUE,
    email            VARCHAR(255) NOT NULL UNIQUE,
    password_hash    VARCHAR(255) NOT NULL,
    weight_kg        FLOAT,
    height_cm        FLOAT,
    fitness_goal     VARCHAR(40),          -- e.g. 'Lose Weight', 'Gain Muscle'
    target_calories  INT,                  -- calculated via backend logic
    target_protein_g INT,
    target_carbs_g   INT,
    target_fats_g    INT,
    created_at       TIMESTAMP NOT NULL DEFAULT NOW()
);

-- 2. Meals table (Member 2's Filter & Member 5's Vendor Portal)
CREATE TABLE meals (
    meal_id        SERIAL PRIMARY KEY,
    vendor_id      INT NOT NULL REFERENCES vendors(vendor_id) ON DELETE CASCADE,
    name           VARCHAR(120) NOT NULL,
    base_price     DECIMAL(8,2) NOT NULL,
    base_calories  INT NOT NULL,
    base_protein_g INT NOT NULL,
    base_carbs_g   INT NOT NULL,
    base_fats_g    INT NOT NULL,
    is_available   BOOLEAN NOT NULL DEFAULT TRUE
);

-- 3. Ingredients table (Member 3's Interactive Meal-Builder)
CREATE TABLE ingredients (
    ingredient_id     SERIAL PRIMARY KEY,
    meal_id           INT NOT NULL REFERENCES meals(meal_id) ON DELETE CASCADE,
    ingredient_name   VARCHAR(120) NOT NULL,   -- e.g. 'Extra Chicken Breast'
    unit_mass_g       INT NOT NULL,
    added_price       DECIMAL(8,2) NOT NULL DEFAULT 0,
    calories_per_unit INT NOT NULL,
    protein_per_unit  INT NOT NULL,
    carbs_per_unit    INT NOT NULL,
    fats_per_unit     INT NOT NULL
);

-- 4. Daily_Logs table (Member 4's Daily Fitness Dashboard, Story 11)
CREATE TABLE daily_logs (
    log_id             SERIAL PRIMARY KEY,
    user_id            INT NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    date               DATE NOT NULL,
    consumed_calories  INT NOT NULL DEFAULT 0,
    consumed_protein_g INT NOT NULL DEFAULT 0,
    consumed_carbs_g   INT NOT NULL DEFAULT 0,
    consumed_fats_g    INT NOT NULL DEFAULT 0,
    UNIQUE (user_id, date)                     -- one log row per user per day
);

-- 5. Subscription_Schedules table (Member 6's Subscription Engine)
CREATE TABLE subscription_schedules (
    schedule_id   SERIAL PRIMARY KEY,
    user_id       INT NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    day_of_week   VARCHAR(10) NOT NULL,        -- 'Monday' .. 'Friday'
    meal_id       INT NOT NULL REFERENCES meals(meal_id),
    delivery_time TIME NOT NULL
);

-- Orders tables (extension of the blueprint required by Stories 9 & 10:
-- cart conversion, checkout records, and the Daily_Logs hand-off)
CREATE TABLE orders (
    order_id        SERIAL PRIMARY KEY,
    user_id         INT NOT NULL REFERENCES users(user_id),
    ordered_at      TIMESTAMP NOT NULL DEFAULT NOW(),
    total_price     DECIMAL(10,2) NOT NULL,
    total_calories  INT NOT NULL,
    total_protein_g INT NOT NULL,
    total_carbs_g   INT NOT NULL,
    total_fats_g    INT NOT NULL
);

CREATE TABLE order_items (
    order_item_id SERIAL PRIMARY KEY,
    order_id      INT NOT NULL REFERENCES orders(order_id) ON DELETE CASCADE,
    meal_id       INT NOT NULL REFERENCES meals(meal_id),
    quantity      INT NOT NULL DEFAULT 1,
    customization JSONB,                       -- ingredient modifications (Story 3)
    line_price    DECIMAL(10,2) NOT NULL
);

-- Helpful indexes for the filter & dashboard queries
CREATE INDEX idx_meals_macros ON meals (base_calories, base_protein_g, base_carbs_g, base_fats_g);
CREATE INDEX idx_daily_logs_user_date ON daily_logs (user_id, date);
