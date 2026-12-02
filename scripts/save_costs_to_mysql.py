
import boto3
import mysql.connector
import os

from datetime import date, timedelta
from decimal import Decimal
from dotenv import load_dotenv
from botocore.exceptions import ClientError, BotoCoreError

load_dotenv()


def save_aws_costs():

    connection = None

    try:
        # 1. Connect to AWS
        session = boto3.Session(
            profile_name="cloudfinops",
            region_name="us-east-1"
        )

        ce = session.client("ce")
        sts = session.client("sts")

        account_id = sts.get_caller_identity()["Account"]

        print("AWS Account ID:", account_id)

        # 2. Connect to MySQL
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        cursor = connection.cursor()

        print("MySQL connected successfully!")

        # 3. Register AWS account
        cursor.execute("""
            INSERT INTO cloud_accounts
            (account_id, cloud_provider, account_name)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE
            cloud_provider = VALUES(cloud_provider)
        """, (account_id, "AWS", "CloudFinOps AWS Account"))

        # 4. Define date range
        end_date = date.today()
        start_date = end_date - timedelta(days=30)

        print("Fetching AWS costs...")
        print("Start:", start_date)
        print("End:", end_date)

        params = {
            "TimePeriod": {
                "Start": start_date.isoformat(),
                "End": end_date.isoformat()
            },
            "Granularity": "DAILY",
            "Metrics": ["UnblendedCost"],
            "GroupBy": [
                {
                    "Type": "DIMENSION",
                    "Key": "SERVICE"
                }
            ]
        }

        records = []

        # 5. Fetch cost data with pagination
        while True:

            response = ce.get_cost_and_usage(**params)

            for day in response["ResultsByTime"]:

                usage_date = day["TimePeriod"]["Start"]

                for group in day.get("Groups", []):

                    service_name = group["Keys"][0]

                    cost_data = group["Metrics"]["UnblendedCost"]

                    cost = Decimal(cost_data["Amount"])
                    currency = cost_data["Unit"]

                    records.append((
                        account_id,
                        usage_date,
                        service_name,
                        cost,
                        currency,
                        "UnblendedCost"
                    ))

            next_token = response.get("NextPageToken")

            if not next_token:
                break

            params["NextPageToken"] = next_token

        print("Records fetched:", len(records))

        # 6. Insert or update MySQL records
        if records:

            sql = """
                INSERT INTO service_costs
                (
                    account_id,
                    usage_date,
                    service_name,
                    cost,
                    currency,
                    cost_metric
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    cost = VALUES(cost),
                    updated_at = CURRENT_TIMESTAMP
            """

            cursor.executemany(sql, records)

        connection.commit()

        print("AWS cost data saved successfully!")
        print("Records processed:", len(records))

        # 7. Verify stored records
        cursor.execute("""
            SELECT COUNT(*)
            FROM service_costs
            WHERE account_id = %s
              AND usage_date >= %s
              AND usage_date < %s
        """, (account_id, start_date, end_date))

        total = cursor.fetchone()[0]

        print("Total records for date range:", total)

        cursor.close()

    except (ClientError, BotoCoreError) as error:
        if connection and connection.is_connected():
            connection.rollback()
        print("AWS Error:", error)

    except mysql.connector.Error as error:
        if connection and connection.is_connected():
            connection.rollback()
        print("MySQL Error:", error)

    except Exception as error:
        if connection and connection.is_connected():
            connection.rollback()
        print("Unexpected Error:", error)

    finally:
        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    save_aws_costs()
