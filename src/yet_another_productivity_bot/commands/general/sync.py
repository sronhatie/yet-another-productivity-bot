async def sync(client, message):
    if message.guild is None:
        return

    client.tree.copy_global_to(guild=message.guild)
    synced = await client.tree.sync(guild=message.guild)

    await message.channel.send(f"synced {len(synced)} commands")
