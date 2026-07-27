import pandas as pd
import random


disaster_types = [
    "Flood",
    "Earthquake",
    "Cyclone",
    "Wildfire",
    "Landslide"
]


road_conditions = [
    "Open",
    "Blocked"
]


data = []


for i in range(10000):


    disaster = random.choice(disaster_types)

    people = random.randint(50, 2000)

    children = random.randint(0, int(people * 0.35))

    elderly = random.randint(0, int(people * 0.25))

    injured = random.randint(0, int(people * 0.3))

    missing = random.randint(0, int(people * 0.15))


    houses_damaged = random.randint(
        0,
        int(people * 0.8)
    )


    food_days = random.randint(0, 20)

    water_days = random.randint(0, 20)


    hospital_distance = random.randint(
        1,
        100
    )


    relief_distance = random.randint(
        1,
        100
    )


    road = random.choice(
        road_conditions
    )


    power_failure = random.choice(
        [0,1]
    )


    weather = random.randint(
        1,
        5
    )



    score = 0



    # Population impact

    if people > 1000:
        score += 5

    elif people > 500:
        score += 3



    # Injuries

    if injured > 200:
        score += 6

    elif injured > 50:
        score += 3



    # Missing people

    if missing > 100:
        score += 5



    # Damaged houses

    if houses_damaged > 500:
        score += 4



    # Food shortage

    if food_days < 3:
        score += 4



    # Water shortage

    if water_days < 3:
        score += 5



    # Medical access

    if hospital_distance > 50:
        score += 3



    # Relief access

    if relief_distance > 50:
        score += 3



    # Roads

    if road == "Blocked":
        score += 4



    # Weather

    if weather >= 4:
        score += 4



    # Disaster severity adjustment

    if disaster in [
        "Earthquake",
        "Cyclone"
    ]:
        score += 2




    # Assign priority

    if score >= 20:

        priority = "Critical"


    elif score >= 13:

        priority = "High"


    elif score >= 7:

        priority = "Medium"


    else:

        priority = "Low"




    data.append([

        disaster,

        people,

        children,

        elderly,

        injured,

        missing,

        houses_damaged,

        food_days,

        water_days,

        hospital_distance,

        relief_distance,

        road,

        power_failure,

        weather,

        priority

    ])




df = pd.DataFrame(

    data,

    columns=[

        "disaster_type",

        "people",

        "children",

        "elderly",

        "injured",

        "missing_people",

        "houses_damaged",

        "food_days",

        "water_days",

        "hospital_distance",

        "relief_distance",

        "road_access",

        "power_failure",

        "weather_severity",

        "priority"

    ]

)



df.to_csv(
    "dataset.csv",
    index=False
)


print("✅ 10,000 realistic disaster records generated!")