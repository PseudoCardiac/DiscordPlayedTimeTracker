from gamer_pippins.config import ConfigManager


async def getChannelFromID(userID: int, type: str):
    user = ConfigManager.userid2Channel.get(str(userID))
    if not user:
        return False
    
    channelID = user[type]
    return await ConfigManager.gamingGuild.fetch_channel(channelID)