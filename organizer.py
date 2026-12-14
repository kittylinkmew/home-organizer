def add_room(home_data,room_name):
    if room_name in home_data or room_name == "":
        return False
    else:
        home_data.update({room_name:{"subcategories":{},"items":[]}})
        return True
