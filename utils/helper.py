def get_priority_message(priority):


    messages = {


        "Critical":
        "Immediate rescue deployment required. Send medical aid, food, and water immediately.",



        "High":
        "Urgent assistance required. Prepare relief resources quickly.",



        "Medium":
        "Situation requires monitoring and planned support.",



        "Low":
        "Current conditions appear stable. Continue observation."

    }



    return messages.get(
        priority,
        "No recommendation available."
    )





def get_priority_color(priority):


    colors = {


        "Critical":"red",

        "High":"orange",

        "Medium":"yellow",

        "Low":"green"

    }


    return colors.get(
        priority,
        "white"
    )