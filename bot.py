import discord
from google import genai

# Add your NEW API keys here
DISCORD_TOKEN = "PASTE_YOUR_DISCORD_BOT_TOKEN_HERE"
GEMINI_API_KEY = "PASTE_YOUR_GEMINI_API_KEY_HERE"

# Connect to Gemini AI
ai = genai.Client(api_key=GEMINI_API_KEY)

# Discord bot settings
intents = discord.Intents.default()
intents.message_content = True

bot = discord.Client(intents=intents)


@bot.event
async def on_ready():
    print(f"Bot is online: {bot.user}")


@bot.event
async def on_message(message):
    # Ignore messages sent by bots
    if message.author.bot:
        return

    # Reply only when the bot is mentioned
    if bot.user not in message.mentions:
        return

    question = message.content
    question = question.replace(f"<@{bot.user.id}>", "")
    question = question.replace(f"<@!{bot.user.id}>", "")
    question = question.strip()

    if not question:
        await message.reply("Please ask me something!")
        return

    async with message.channel.typing():
        response = await ai.aio.models.generate_content(
            model="gemini-2.5-flash",
            contents=question
        )

    answer = response.text or "Sorry, I couldn't generate a response."
    await message.reply(answer[:2000])


bot.run(DISCORD_TOKEN)
