import discord


@discord.app_commands.command()
async def ping(interaction: discord.Interaction):
    """shows the bots WebSocket latency"""
    await interaction.response.send_message(
        f"pong took {round(interaction.client.latency * 1000, 2)} ms", ephemeral=True
    )
