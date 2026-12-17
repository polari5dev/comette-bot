###### me when i import ######
import signal as sig, sys, time, discord, asyncio, os, json, traceback
#      ^ sigint catch      ^wait ^...duh
from discord.ext import commands
import nanoid as nid
#    ^msg uuid ^
#
# yes i need all of these.....
# 
#

# Here's the config.json code so far:
# {
#  "sensitive": {
#    "Token": "YOUR_TOKEN_HERE",
#    "Guild": "YOUR_GUILD_HERE"
#  },
#  "More": "goes here..."
#}

si = "[INFO]"
sw = "[WARN]"
se = "[ERROR]"

###### Define your fart ###### 
try:
  with open("./config/config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

except FileNotFoundError:
  print(f"{se} config.json does not exist!")
  sys.exit(78)

except PermissionError:
  print(f"{se} Cannot access config.json!")
  sys.exit(78)

except json.JSONDecodeError:
  print(f"{se} config.json contains invalid JSON!")
  sys.exit(78)

except OSError as e:
  print(f"{se} Could not read config.json: {e}")
  sys.exit(78)

try:
  TOKEN = config["sensitive"]["Token"]
  GUILD = config["sensitive"]["Guild"]
except (KeyError, TypeError):
  print(f"{se} Invalid config structure!")
  sys.exit(78)

if not isinstance(TOKEN, str) or not TOKEN.strip():
  print(f"{se} Token is missing or invalid!")
  sys.exit(78)

if not isinstance(GUILD, str) or not GUILD.strip():
  print(f"{se} Guild is missing or invalid!")
  sys.exit(78)

###### Def. phuncktions ######
awasleep = asyncio.sleep

###### Actual code! 0_0 ######
print(f"{si} Initializing!")


###### Main block...... ######

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True
intents.guilds = True
intents.messages = True
intents.reactions = True
intents.voice_states = True
intents.guild_messages = True
intents.guild_reactions = True
intents.dm_messages = True

client = commands.Bot(command_prefix="!", intents=intents)


###### !clear — clean out Comette's messages in a DM :3

async def wipe_own_messages(channel):
  me = client.user
  if me is None:
    return 0, 0
  deleted = 0
  left = 0
  async for msg in channel.history(limit=None):
    if msg.author.id != me.id:
      left += 1
      continue
    try:
      await msg.delete()
      deleted += 1
    except discord.NotFound:
      pass
    except discord.Forbidden:
      left += 1
    await awasleep(0.3)     # ~3/s, keeps the delete ratelimit happy
  return deleted, left


@client.command(name="clear", aliases=["wipe"])
async def clear(ctx):
  """delete Comette's own messages from this DM"""
  if ctx.guild is not None:
    await ctx.send("that one's DM-only :P")
    return

  deleted, left = await wipe_own_messages(ctx.channel)

  note = f"cleared {deleted} of my messages in here!!"
  if left:
    note += (f"\n-# I can't delete {left} of yours btw >_> you need to delete those yourself...")
  try:
    msg = await ctx.send(note)
    await awasleep(8)                         # let it be read, then leave the DM clean
    await msg.delete()
  except discord.HTTPException:
    pass

  @client.command(name="makechannel", aliases=["mkch"])
async def makechannel(ctx, *, name: str = "new-channel"):
  """create a text channel in this server"""
  if ctx.guild is None:
    await ctx.send("that one's server-only :P")
    return

  perms = getattr(ctx.author, "guild_permissions", None)
  if perms is None or not perms.manage_channels:
    await ctx.send("manage channels required for that!!!")
    return

  slug = "-".join(name.lower().split())[:100] or "new-channel"

  try:
    channel = await ctx.guild.create_text_channel(
      slug, reason=f"!makechannel by {ctx.author}")
  except discord.Forbidden:
    await ctx.send("I'm not allowed!!! give me `Manage Channels` permissions!"
                   "\n-#  xd(Server Settings → Roles → Comette)")
    return

  await ctx.send(f"made {channel.mention} :3")

@client.command(name="cleardm", aliases=["wipedm"])
async def cleardm(ctx, user: discord.User | None = None):
  # staffside clear
  if ctx.guild is None:
    await ctx.send("run this one from the server!!! just use `!clear` in DMs :P")
    return

  perms = getattr(ctx.author, "guild_permissions", None)
  if perms is None or not perms.manage_messages:
    await ctx.send("manage messages required for that!!!")
    return

  if user is None:
    await ctx.send("who? >_> `!cleardm @user`")
    return

  channel = user.dm_channel or await user.create_dm()
  deleted, left = await wipe_own_messages(channel)
  await ctx.send(f"cleared {deleted} of my messages in {user}'s DM :3"
                 + (f" (they still have {left} of their messages in their DMs) " if left else ""))


async def main():

  @client.event
  async def on_ready():
    print(f"{si} Logged in as {client.user}. :]")

    guild = client.get_guild(int(GUILD))
    if guild is None:
      print(f"{sw} Configured guild not found!")

  @client.event
  async def on_message(message):

    if message.author.bot:
      return

    if message.guild is None:
      ctx = await client.get_context(message)
      if ctx.valid:
        await client.invoke(ctx)
        return

      print(f"{si} DM received from {message.author}: {message.content}")
      await message.channel.send(f"Hello, {message.author}! I recieved your DM.")
      return

    await client.process_commands(message)

  @client.command
  async def cleardm(ctx, limit: int = 50):
    # Ensure the command is only used in a DM channel
    if not isinstance(ctx.channel, discord.DMChannel):
      await ctx.send("This command can only be used in DMs!!!")
      return

    deleted_count = 0
    # Fetch message history and delete only the bot's own messages
    async for message in ctx.channel.history(limit=limit):
      if message.author == bot.user:
        await message.delete()
        deleted_count += 1
        # Brief pause to avoid hitting Discord's strict DM rate limits
        await awasleep(0.5)

    confirm = await ctx.send(f"Deleted {deleted_count} of my previous messages.")
    await awasleep(3)
    await confirm.delete()

  print(f"{si} Starting client...")

  async with client:
    await client.start(TOKEN)

  return 0


if __name__ == "__main__":
  exit_code = 0

  try:
    exit_code = asyncio.run(main())

  except KeyboardInterrupt:
    print(f"\n{sw} KeyboardInterrupt detected! Exiting gracefully...")
    exit_code = 130

  except discord.LoginFailure:
    print(f"\n{se} Client could not log in! :[\n(did you use the correct token?)")
    traceback.print_exc()
    exit_code = 2

  except discord.HTTPException:
    print(f"\n{se} Client threw HTTPException! Q~Q\n(check your internet...)")
    traceback.print_exc()
    exit_code = 3

  except Exception:
    print(f"\n{se} Unhandled exception caught! O_O")
    traceback.print_exc()
    exit_code = 1

  finally:
    print(f"\n{si} Goodbye :333")

  sys.exit(exit_code)