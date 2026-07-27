def generate_response_plan(
    priority,
    people,
    injured,
    food_days,
    water_days,
    weather_severity
):

    resources = []


    # Water requirement

    if water_days <= 3:

        resources.append({
            "name": "💧 Water Supply",
            "level": "VERY HIGH",
            "quantity": f"{people * 10} litres/day"
        })

    else:

        resources.append({
            "name": "💧 Water Supply",
            "level": "MEDIUM",
            "quantity": f"{people * 5} litres/day"
        })



    # Food requirement

    if food_days <= 3:

        resources.append({
            "name": "🍱 Food Packages",
            "level": "HIGH",
            "quantity": f"{people * 3} meal packs"
        })

    else:

        resources.append({
            "name": "🍱 Food Packages",
            "level": "LOW",
            "quantity": f"{people} meal packs"
        })




    # Medical requirement

    if injured > 30:

        resources.append({
            "name": "🏥 Medical Support",
            "level": "VERY HIGH",
            "quantity": f"{max(2, injured//20)} medical teams"
        })

    else:

        resources.append({
            "name": "🏥 Medical Support",
            "level": "MEDIUM",
            "quantity": "1 medical team"
        })




    # Shelter

    if priority in ["Critical", "High"]:

        resources.append({
            "name": "⛺ Temporary Shelter",
            "level": "HIGH",
            "quantity": f"{people//4} tents"
        })




    # Rescue teams

    if weather_severity >= 4 or priority == "Critical":

        resources.append({
            "name": "🚑 Rescue Teams",
            "level": "URGENT",
            "quantity": "Multiple rapid response teams"
        })





    # Action plan

    actions = []


    if priority == "Critical":

        actions = [

            "Deploy emergency rescue teams immediately",

            "Provide medical assistance to injured people",

            "Establish temporary relief centres",

            "Ensure food and water distribution"

        ]


    elif priority == "High":

        actions = [

            "Prepare rescue resources",

            "Send essential supplies",

            "Monitor affected area continuously"

        ]


    else:

        actions = [

            "Continue monitoring",

            "Prepare support resources if conditions worsen"

        ]




    return resources, actions