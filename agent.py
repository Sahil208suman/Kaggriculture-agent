def agent(obs):
    player = obs["player"]
    me = obs["farms"][player]
    private = obs["private"]

    fx, fy = me["farmer"]
    tile = me["tiles"][fy][fx]

    market = []

    # Buy wheat seed if we don't have any
    if private["seeds"].get("WHEAT", 0) == 0 and me["money"] >= 10:
        market.append(["BUY_SEED", "WHEAT", 1])

    # Sell any wheat in the shed
    wheat_in_shed = private["shed"].get("WHEAT", 0)
    if wheat_in_shed > 0:
        market.append(["SELL", "WHEAT", wheat_in_shed])

    # Plant wheat on an empty tile
    if tile is None and private["seeds"].get("WHEAT", 0) > 0:
        return {
            "farmer": ["PLANT", "WHEAT"],
            "hands": [],
            "market": market
        }

    # Manage planted wheat
    if isinstance(tile, dict) and tile.get("kind") == "PLANT":
        crop_age = obs["day"] - tile["planted_day"]

        # Harvest when wheat reaches first yield
        if crop_age >= 2:
            return {
                "farmer": ["HARVEST"],
                "hands": [],
                "market": market
            }

        # Water the crop
        if not tile["watered_today"]:
            return {
                "farmer": ["WATER"],
                "hands": [],
                "market": market
            }

    # Otherwise do nothing
    return {
        "farmer": ["PASS"],
        "hands": [],
        "market": market
    }