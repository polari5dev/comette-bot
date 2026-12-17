# Comette
A super duper uper lightweight, FLOSS, kawaii, and open-souce modmail-esque helper bot for Discord!!!

## Contents...
* What's the stack??????
* Future Features... A Creature Feature.... Feature of a Creature........
* What is Comette :o
* How it works does work it worked wowawrk have the work!?!??!???!? .....
* Commands.....
* Req's!!! install these or else you DIE!!!
* instalalataion
* running
* dev't progress
* roadmap.....

## What's the stack??????
- discord.py
- sqlite (future)
- boom thats it!!!!!

## Future Features... A Creature Feature.... Feature of a Creature........
Comette is super and extremely super-ly early in development!! 
<br>
nothing below is finished!!! this is only a plan!

- relay DMs including both text + attachments
- ticket database (using SQLite)
- editable msg templates, so u can rewrite bot messages w/o needing to touch my code or break sumthing >:3
- option for generating invite links (this is useful 4 application-only servers)
- graceful failure handling (blocked bot, left server, unforwardable attachments), notifies channel
- configurable attachment type allowlist (block everything except all specified files (such as .mp4 or .gif))

## What is Comette????
Comette is a bridge between users in DMs and you (and your staff teem) in a (preferably private) Discord server. every ticket gets its own channel so conversations stay separated instead of piling up in one thread >:3

it's supposed to run on super limited hardware! a cheap VPS is plenty, and hosting it somewhere other than your own network is STRONGLY recommended... >_>

## How it works does work it worked wowawrk have the work!?!??!???!? .....
1. a user DMs Comette: `/open concern:"Mallory is bullying my friend!" urgency:"hi"`
2. Comette checks whether the user already has an open ticket. if not, it creates one. if so, it tells the user it can't make >1 ticket at once because it's not gonna be supported in 1.0 >_>
3. staff can chat freely inside the channel! the user sees nothing until a mod uses `/reply` to talk to them :P
4. the staff and user communicate through `/reply` and DMs, respectively until a ticket is `/close`d, after which a user can open another ticket :]

## Commands.....
| Command | Who | What does it do??? |
|---|---|---|
| `/open <concern> [type] [urgency]` | User (DMs) | Opens a ticket; Defaults: type -> inquiry, urgency -> ns (not selected) |
| `/reply <message>` | Staff | Sends a message to the user from the staff team. |
| `/anonreply <message>` | Staff | Ditto, but doesn't name the staff member. |
 