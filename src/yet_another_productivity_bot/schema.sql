CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY, -- unique discord ID
    is_private INTEGER NOT NULL DEFAULT 1, -- whether responses should be ephemeral in servers
    timezone TEXT NOT NULL DEFAULT 'UTC', -- IANA timezones like Asia/Tokyo
    suggestions_enabled INTEGER NOT NULL DEFAULT 0, -- whether the bot sends you daily task suggestions
    suggestion_time TEXT NOT NULL DEFAULT '09:00', -- HH:MM
    suggestion_strategy TEXT NOT NULL DEFAULT 'easiest',
    prefer_same_category INTEGER NOT NULL DEFAULT 1, 
    deadline_reminders_enabled INTEGER NOT NULL DEFAULT 0, -- if the bot should remind the user about aproaching deadlines
    deadline_reminder_offset_minutes INTEGER NOT NULL DEFAULT 1440 -- minutes
);

CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,

    FOREIGN KEY (user_id) REFERENCES users(user_id)
        ON DELETE CASCADE,

    UNIQUE (user_id, id),
    UNIQUE (user_id, name)
);

CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    description TEXT,
    difficulty INTEGER,
    category_id INTEGER,
    due_at TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    completed_at TEXT,
    snoozed_until TEXT,
    is_archived INTEGER NOT NULL DEFAULT 0,
    last_suggested_on TEXT, -- local date of the most recent suggestion (YYYY-MM-DD)
    is_current_suggestion INTEGER NOT NULL DEFAULT 0,

    FOREIGN KEY (user_id) REFERENCES users(user_id)
        ON DELETE CASCADE,
    
    FOREIGN KEY (user_id, category_id) REFERENCES categories(user_id, id)
);

CREATE TABLE IF NOT EXISTS reminders (
    id INTEGER PRIMARY KEY,
    task_id INTEGER NOT NULL,
    message TEXT, -- optional message for the reminder
    remind_at TEXT NOT NULL, -- UTC timestamp

    FOREIGN KEY (task_id) REFERENCES tasks(id)
        ON DELETE CASCADE,

    UNIQUE (task_id, remind_at)
);

-- triggers

CREATE TRIGGER IF NOT EXISTS clear_task_category
BEFORE DELETE ON categories
FOR EACH ROW
BEGIN
    UPDATE tasks
    SET category_id = NULL
    WHERE user_id = OLD.user_id
        AND category_id = OLD.id;
END;

CREATE TRIGGER IF NOT EXISTS clear_reminders_once_task_is_completed
AFTER UPDATE OF completed_at ON tasks
FOR EACH ROW
WHEN OLD.completed_at IS NULL
    AND NEW.completed_at IS NOT NULL
BEGIN
    DELETE FROM reminders
    WHERE task_id = NEW.id;
END;
