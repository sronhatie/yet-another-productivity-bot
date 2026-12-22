i dont know i need to think of the database schema first so for that i need to know what data to even store in the db.  

## commands?

- /add - create a task (name, description, difficulty, category, due date)
- /edit - modify a task
- /delete - delete a task
- /list - display tasks
- /complete - complete a task
- /undo - reopen a completed task
- /settings - display all the settings you can modify?
- /create category - maybe the create command could create other stuff? not sure, maybe u can be able to create categories in the settings command?
- /suggest - suggests a task, or shows the same task that you already got for the day, if you already completed a task, this will give you a new task for the day
- /harder - change the task to something harder
- /easier - change the task to something easier
- /skip - suggests another task

now like i want the bot to suggest a task everyday at your set time u know.  
so hmm in the settings thingy you should be able to modify:

- display visibility (emphmeral or something like that)
- when to suggest a task (turning it off entirely)
- not sure need more thoughts

i dont wanna add statistics and whatnot. i dont want you to feel bad for no completing a task for the day. 

but a /history command would be good to display all the completed tasks. but hmm i dont know, maybe thatll be too many stuff? so maybe show only the recent 25 tasks? not sure if theres any need to show more . but then again it would be cool to see ur first task ever completed so im not really sure about it.

hmmm i guess it would be good to have like a command like /calendar or something like or /deadlines to show u all the due dates u have so yes u can see when u need to complete the tasks. 

okays ive decided what to make. itll be in `roadmap.md`

okays so for the schema i need 

- users - stores discord_id and every setting for the user i guess. 
- tasks - stores tasks and their stuff
- categories - stores user created categories
- suggestions - keeps track of previously added suggestions and when. so we dont suggest the same thing twice.
- reminders - this is if i add the reminders feature, if not oh welp. but imo better to include it now than having to add it in the future

eh ive decided o remove suggestions table and incorporate smething in tasks  

cause like i don t really need to know much apart when it was last suggested to not suggest it again on the same day.
