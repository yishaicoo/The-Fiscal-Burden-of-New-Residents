import os
from dotenv import find_dotenv, load_dotenv
import pandas as pd
import numpy as np
from sqlalchemy.orm import Session
from sqlalchemy import create_engine, text
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

load_dotenv(find_dotenv())
db_name = "Alenu_cuty_badgets"
username = os.getenv("username")
password = os.getenv("password")
host = os.getenv("host")
port = os.getenv("port")
engine = create_engine(
    f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{db_name}"
)


def clean_str(s):
    return (
        s.astype(str)
        .str.replace(r"\d+", "", regex=True)
        .str.replace("-", " ", regex=False)
        .str.replace("'", "", regex=False)
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )


def get_DB():
    df = pd.read_sql(
        """
    SELECT r.שם_רשות, r.שנת_דוח,r.קוד_רשות,
    CASE
        WHEN r.קוד = 4512 THEN 'סהכ שירותים ממלכתיים - תשלומים'
        WHEN r.קוד = 4509 THEN 'סהכ שירותים מקומיים - תשלומים'
        WHEN r.קוד = 2973 THEN 'סך כל ההוצאות'
        WHEN r.קוד = 1381 THEN 'סהכ שירותים מקומיים - תקבולים'
        WHEN r.קוד = 1405 THEN 'סהכ שרותים ממלכתיים - תקבולים'
        WHEN r.קוד = 2963 THEN 'סך כל ההכנסות'
        WHEN r.קוד = 286 THEN 'תקבולים בשנת הדוח הטל השבחה'
        WHEN r.קוד = 13942 THEN 'ארנונה למגורים' 
        WHEN r.קוד = 4349 THEN 'ארנונה אחרת' 
        WHEN r.קוד = 2136 THEN 'מר_ארנונה'
        WHEN r.קוד = 2152 THEN 'מר_מלון'
        WHEN r.קוד = 2140 THEN 'מר_משרדים'
        WHEN r.קוד = 2156 THEN 'מר_מלאכה'
        WHEN r.קוד = 1396 THEN 'הכנסות_דת'
        WHEN r.קוד = 1366 THEN 'הכנסות_חגיגות_מבצעים_וארועים'
        WHEN r.קוד = 1384 THEN 'הכנסות_חינוך'
        WHEN r.קוד = 1393 THEN 'הכנסות_רווחה'
        WHEN r.קוד = 1357 THEN 'הכנסות_שמירה_וביטחון'
        WHEN r.קוד = 1354 THEN 'הכנסות_תברואה'
        WHEN r.קוד = 1387 THEN 'הכנסות_תרבות'  
        WHEN r.קוד = 1498 THEN 'הוצאות_דת'
        WHEN r.קוד = 1468 THEN 'הוצאות_חגיגות_מבצעים_וארועים'
        WHEN r.קוד = 1486 THEN 'הוצאות_חינוך'
        WHEN r.קוד = 1495 THEN 'הוצאות_רווחה'
        WHEN r.קוד = 1459 THEN 'הוצאות_שמירה_וביטחון'
        WHEN r.קוד = 1456 THEN 'הוצאות_תברואה'
        WHEN r.קוד = 1489 THEN 'הוצאות_תרבות'
    END AS סעיף,
    SUM(r.ערך) AS sum
    FROM reports r
    WHERE r.קוד IN (4512,4509,2973,1381,1405,2963,286,13942,4349,2136,2152,2140,2156,
                    1498, 1468, 1486, 1495, 1459,1456, 1489,
                    1396,1366,1384,1393,1357,1354,1387
                    )
    and (r.שנת_דוח >= '2023')
    GROUP BY 1, 2,3,4;
    """,
        engine,
    )
    df = df.pivot_table(
        index=["שם_רשות", "שנת_דוח", "קוד_רשות"], columns="סעיף", values="sum"
    ).reset_index()
    df["שם_רשות"] = clean_str(df["שם_רשות"])

    df = df.fillna(0)
    df["קוד_רשות"] = df["קוד_רשות"].astype(str).str.split(".").str[0]
    df["שנת_דוח"] = df["שנת_דוח"].astype(str).str.split(".").str[0]
    s = df["קוד_רשות"].astype(str)
    m = s.str.len() == 5
    df.loc[m, "קוד_רשות"] = "0" + s[m].str[1:]
    df["קוד_רשות"] = df["קוד_רשות"].astype(str).str.zfill(5)
    return df


def main():
    df_info = pd.read_csv(
        "./data/clean/city_info.csv", dtype={"סמל_ישוב": str, "שנה": str}
    )
    df = get_DB()
    df = pd.merge(
        df,
        df_info,
        left_on=["קוד_רשות", "שנת_דוח"],
        right_on=["סמל_ישוב", "שנה"],
        how="left",
    )

    df = df.drop(columns=[c for c in df.columns if c.endswith("_y")])
    df.columns = df.columns.str.replace("_x$", "", regex=True)

    # # data culculate
    df["תשלומים_סהכ_שירותים"] = (
        df["סהכ שירותים ממלכתיים - תשלומים"] + df["סהכ שירותים מקומיים - תשלומים"]
    )
    df["תקבולים_סהכ_שירותים"] = (
        df["סהכ שרותים ממלכתיים - תקבולים"]
        + df["סהכ שירותים מקומיים - תקבולים"]
        + df["ארנונה למגורים"]
    )
    df["שירותים_יתרה"] = df["תשלומים_סהכ_שירותים"] - df["תקבולים_סהכ_שירותים"]
    df["הוצאות_תושב"] = (
        df["תשלומים_סהכ_שירותים"].div(df["Total_Population"], axis=0) * 1000
    )
    df["יתרה_שירותים_לפי_תושב"] = (df["שירותים_יתרה"] * 1000) / df["Total_Population"]
    df["עלות_שירותים_בניכוי_תשלומים_ממשלתיים"] = (
        df["תשלומים_סהכ_שירותים"] - (df["סהכ שרותים ממלכתיים - תקבולים"])
    )
    df = df.drop_duplicates(subset=["שם_רשות", "שנת_דוח"])

    # clean colloumn
    df.columns = df.columns.str.replace(r"[\'\"׳״]", "", regex=True)

    # coulculat data
    df["add_pepole"] = df["סהכ"].fillna(0) * df["Average_size_of_household"]
    df["new_Total_Population"] = df["Total_Population"] + df["add_pepole"]
    df["add_Population_change"] = (df["add_pepole"] / df["Total_Population"]) * 100

    df.to_csv("./data/clean/Data.csv", index=False)


if __name__ == "__main__":
    main()
