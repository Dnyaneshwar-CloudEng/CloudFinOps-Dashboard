
import boto3
import mysql.connector
import os

from dotenv import load_dotenv
from datetime import date, timedelta
from botocore.exceptions import ClientError

load_dotenv()


def collect_aws_costs():

    connection = None
    cursor = None

    try:
        # Connect to AWS Cost Explorer
        client = boto3.client(
            "ce",
            region_name="us-east-1"
        )

        # Get previous 30 days of AWS costs
        end_date = date.today()
        start_date = end_date - timedelta(days=30)

        response = client.get_cost_and_usage(
            TimePeriod={
                "Start": start_date.isoformat(),
                "End": end_date.isoformat()
            },
            Granularity="DAILY",
            Metrics=["UnblendedCost"],
            GroupBy=[
                {
                    "Type": "DIMENSION",
                    "Key": "SERVICE"
                }
            ]
        )

        # Connect to MySQL
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        cursor = connection.cursor()

        insert_query = """
            INSERT INTO aws_costs
            (service_name, usage_date, cost, currency)
            VALUES (%s, %s, %s, %s)
        """

        records = []

        for period in response["ResultsByTime"]:

            usage_date = period["TimePeriod"]["Start"]

            for group in period.get("Groups", []):

                service_name = group["Keys"][0]
                amount = float(
                    group["Metrics"]["UnblendedCost"]["Amount"]
                )
                currency = group["Metrics"]["UnblendedCost"]["Unit"]

                records.append((
                    service_name,
                    usage_date,
                    amount,
                    currency
                ))

        if records:
            cursor.executemany(insert_query, records)
            connection.commit()

        print("\n========== CloudFinOps Cost Collection ==========")
        print("AWS cost data collected successfully!")
        print(f"Total records inserted: {len(records)}")

    except ClientError as error:
        print("AWS API Error:", error)

    except mysql.connector.Error as error:
        print("MySQL Error:", error)

    except Exception as error:
        print("Unexpected Error:", error)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    collect_aws_costs()