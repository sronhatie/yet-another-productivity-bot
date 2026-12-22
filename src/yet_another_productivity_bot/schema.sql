CREATE TABLE IF NOT EXISTS users (
    discord_id INTEGER PRIMARY KEY, -- unique discord ID
    is_private INTEGER NOT NULL DEFAULT 1, -- whether responses should be ephemeral in servers
    timezone TEXT NOT NULL DEFAULT 'UTC', -- IANA timezones like Asia/Tokyo
    suggestions_enabled INTEGER NOT NULL DEFAULT 0, -- whether the bot sends you daily task suggestions
    suggestion_time TEXT NOT NULL DEFAULT '09:00', -- HH:MM
    suggestion_strategy TEXT NOT NULL DEFAULT 'easiest',
    prefer_same_category INTEGER NOT NULL DEFAULT 1, 
    deadline_reminders_enabled INTEGER NOT NULL DEFAULT 0, -- if the bot should remind the user about aproaching deadlines
    deadline_reminder_offset_minutes INTEGER NOT NULL DEFAULT 1440 -- minutes
);

CREATE TABLE IF NOT EXISTS users (
    
);

CREATE TABLE IF NOT EXISTS categories (
    
);

CREATE TABLE IF NOT EXISTS suggestions (
    
);

CREATE TABLE IF NOT EXISTS reminders (
    
);
