# database schema

just gave ai to change my sql thingie to mermaid, cause draw.io was not cooperating with my sql code for some reason. 

```mermaid
erDiagram
    users ||..o{ categories : creates
    users ||..o{ tasks : owns
    categories o|..o{ tasks : contains
    tasks ||..o{ reminders : has

    users {
        INTEGER user_id PK
        INTEGER is_private
        TEXT timezone
        INTEGER suggestions_enabled
        TEXT suggestion_time
        TEXT suggestion_strategy
        INTEGER prefer_same_category
        INTEGER deadline_reminders_enabled
        INTEGER deadline_reminder_offset_minutes
    }

    categories {
        INTEGER id PK
        INTEGER user_id FK
        TEXT name
    }

    tasks {
        INTEGER id PK
        INTEGER user_id FK
        TEXT name
        TEXT description
        INTEGER difficulty
        INTEGER category_id FK
        TEXT due_at
        TEXT created_at
        TEXT completed_at
        TEXT snoozed_until
        INTEGER is_archived
        TEXT last_suggested_on
        INTEGER is_current_suggestion
    }

    reminders {
        INTEGER id PK
        INTEGER task_id FK
        TEXT message
        TEXT remind_at
    }
```

## Triggers

- `clear_task_category` - makes task categories to NULL when you delete a category
- `clear_reminders_once_task_is_completed` - deletes all specific task reminders when you complete the task
