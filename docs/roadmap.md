ill be completing these in no particular order, or maybe i will who knows. whatever seems easy to do ill do it yay. 

i might not even complete all the commands, i may add other commands in the future, u never know, ill just do whatever i want. 

ive not included any achievements or daily tracking or whatnot. no stats no nothing. dont want this to turn into a thingy where you feel bad for not keeping ur streak or whatnot. 

u just see a task and u either complete it or u dont, thats it. no benefits to completing it and no benefits to not completing it, so u dont feel any guilt. 

## general design principles

- all commands should be usable in direct messages
- all functionality should be accessible through slash commands
- buttons and other interactive components should be available where appropriate
- tasks and settings should be associated with discord users rather than servers
- responses should be private by default
- automatic suggestions and reminders should be optional
- no streaks, achievements, productivity scores or other forms of gamification

## tasks

- [ ] `add` - create a new task
- [ ] `edit` - edit an existing task
- [ ] `delete` - delete a task
- [ ] `view` - display detailed information about a task
- [ ] `list` - display active tasks with optional filtering and sorting
- [ ] `complete` - complete a specified tasks or currect one
- [ ] `undo` - reopen a completed task
- [ ] `snooze` - temporarily exclude a task from suggestions
- [ ] `unsnooze` - make a snoozed task available again
- [ ] `history` - browse completed tasks
- [ ] `deadlines` - display tasks with upcoming deadlines and overdue deadlines

## suggestions

- [ ] `suggest` - display the current suggestion or generate a new one (also have a random setting to suggest a completely random one or like maybe even have a strategy filter like strategy random, easiest, hardest, deadline)
- [ ] `harder` - suggest a more difficult task
- [ ] `easier` - suggest an easier task
- [ ] `skip` - suggests a different task

## categories

- [ ] `category create` - create a custom category
- [ ] `category edit` - modify an existing category
- [ ] `category delete` - delete a category without deleting its tasks
- [ ] `category list` - display all available categories

## reminders 

- [ ] `reminder create` - schedule a reminder for a task
- [ ] `reminder edit` - modify an existing reminder
- [ ] `reminder delete` - cancel a reminder
- [ ] `reminder list` - display scheduled reminders

## settings

- [ ] `settings view` - display current settings and available options
- [ ] `settings visibility` - configure private or public responses
- [ ] `settings timezone` - set the users timezone
- [ ] `settings schedule` - configure automatic suggestions, including time and days and you could disable automatic suggestions entirely
- [ ] `settings suggestions` - configure how tasks are selected (idonno depends on what logic ill implement for suggestions i guess)
- [ ] `settings defaults` - configures the default values for newly created tasks (not sure about this one yet)
- [ ] `settings reminders` - configure automatic deadline reminders (idonno if youd like to be reminded about tasks that are about to end in a day or something)
- [ ] `settings reset` - restores default settings

## general

- [ ] `setup` - guide the user through the initial configuration (make this optional, not manditory. the user should use the bot without setting anything up. plus everything will be managed through settings)
- [ ] `help` - displays available commands
- [ ] `about` - display bot information, version and repo link i guess
- [ ] `feedback` - just link the repo so theyre able to report bugs or suggest features

## data stuff

- [ ] `data export` - export personal task, categories, reminders, settings and other user created data i guess (not sure how ill do that yet but yes)
- [ ] `data import` - import previously exported data
- [ ] `data delete` - deletes all personal data after confirmation
- [ ] `data privacy` - explain what data is stored and how its used (very important stuff)

## maybe ill add these??

- [ ] `recurring create` - create a recurring task. (great for stuff that u wanna do everyday)
- [ ] `recurring edit` - modify a recurring task
- [ ] `recurring delete` - delete a recurring task
- [ ] `recurring list` - lists all recurring tasks
- [ ] `calendar` - display all tasks in a calendar format (only the ones with due dates)
- [ ] `archive` - hide a task without completing it or deleting it
- [ ] `unarchive` - restores an archived task 

for the archive stuff i guess i could add like /list archived or something. just add more functionality to list. 


