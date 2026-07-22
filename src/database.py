import sqlite3
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "analytics.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS analytics (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Timestamp TEXT,

    Current_gNBs INTEGER,
    Current_AMF_UEs INTEGER,
    Current_AMF_Sessions INTEGER,

    INFO INTEGER,
    ERROR INTEGER,

    UE_Registration_Attempts INTEGER,
    Known_UE_Identifications INTEGER,

    Configuration_Updates INTEGER,

    UE_Context_Releases INTEGER,

    SM_Context_Modify_Requests INTEGER,
    SM_Context_Releases INTEGER,

    NF_Endpoint_Setups INTEGER,
    NF_Endpoint_Releases INTEGER,

    HTTP_404_Errors INTEGER
)
""")

conn.commit()
conn.close()


def insert_analytics(summary):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO analytics (
            Timestamp,
            Current_gNBs,
            Current_AMF_UEs,
            Current_AMF_Sessions,
            INFO,
            ERROR,
            UE_Registration_Attempts,
            Known_UE_Identifications,
            Configuration_Updates,
            UE_Context_Releases,
            SM_Context_Modify_Requests,
            SM_Context_Releases,
            NF_Endpoint_Setups,
            NF_Endpoint_Releases,
            HTTP_404_Errors
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            summary["Current gNBs"],
            summary["Current AMF UEs"],
            summary["Current AMF Sessions"],
            summary["INFO"],
            summary["ERROR"],
            summary["UE Registration Attempts"],
            summary["Known UE Identifications"],
            summary["Configuration Updates"],
            summary["UE Context Releases"],
            summary["SM Context Modify Requests"],
            summary["SM Context Releases"],
            summary["NF Endpoint Setups"],
            summary["NF Endpoint Releases"],
            summary["HTTP 404 Errors"]
        )
    )
    conn.commit()
    conn.close()


def get_latest_analytics():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM analytics
        ORDER BY ID DESC
        LIMIT 1
    """)

    row = cursor.fetchone()
    conn.close()
    return row

def get_all_analytics():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM analytics
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_recent_analytics(limit):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM analytics
        ORDER BY id DESC
        LIMIT ?;
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows