import discord


@discord.app_commands.command()
async def ping(interaction: discord.Interaction):
    """returns pong"""
    await interaction.response.send_message("pong", ephemeral=True)
