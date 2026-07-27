import sqlite3
from datetime import datetime


DATABASE = "aidSync_history.db"




# ---------------- CREATE DATABASE ----------------

def create_database():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()


    cursor.execute("""

    CREATE TABLE IF NOT EXISTS predictions (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        date TEXT,

        disaster_type TEXT,

        people INTEGER,

        priority TEXT,

        confidence REAL

    )

    """)


    conn.commit()

    conn.close()






# ---------------- SAVE PREDICTION ----------------

def save_prediction(

    disaster_type,

    people,

    priority,

    confidence

):


    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()



    cursor.execute(

        """

        INSERT INTO predictions

        (date, disaster_type, people, priority, confidence)

        VALUES (?, ?, ?, ?, ?)

        """,

        (

            datetime.now().strftime(
                "%d-%m-%Y %H:%M"
            ),

            disaster_type,

            people,

            priority,

            confidence

        )

    )


    conn.commit()

    conn.close()







# ---------------- DASHBOARD STATS ----------------

def get_history_stats():


    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()



    stats = {}



    for level in [

        "Critical",

        "High",

        "Medium",

        "Low"

    ]:


        cursor.execute(

            """
            SELECT COUNT(*)
            FROM predictions
            WHERE priority=?
            """,

            (level,)

        )


        stats[level.lower()] = cursor.fetchone()[0]




    cursor.execute(
        "SELECT COUNT(*) FROM predictions"
    )


    stats["total"] = cursor.fetchone()[0]



    conn.close()


    return stats







# ---------------- RECENT CASES ----------------

def get_recent_cases():


    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()



    cursor.execute(

        """

        SELECT date,
               disaster_type,
               people,
               priority,
               confidence

        FROM predictions

        ORDER BY id DESC

        LIMIT 10

        """

    )



    cases = cursor.fetchall()


    conn.close()



    return cases








# ---------------- DISASTER DISTRIBUTION ----------------

def get_disaster_distribution():


    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()



    cursor.execute(

        """

        SELECT disaster_type,
        COUNT(*)

        FROM predictions

        GROUP BY disaster_type

        """

    )


    data = cursor.fetchall()


    conn.close()



    return data







# ---------------- AVERAGE CONFIDENCE ----------------

def get_average_confidence():


    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()



    cursor.execute(

        """

        SELECT AVG(confidence)

        FROM predictions

        """

    )


    result = cursor.fetchone()[0]


    conn.close()



    if result:

        return round(result,2)


    return 0







# Create database automatically

create_database()