
import boto3
from datetime import date, timedelta
from botocore.exceptions import ClientError

try:
    # Create AWS session
    session = boto3.Session(
        profile_name="cloudfinops",
        region_name="us-east-1"
    )

    # Connect to Cost Explorer
    ce = session.client("ce")

    # Retrieve the previous 7 days
    end_date = date.today()
    start_date = end_date - timedelta(days=7)

    response = ce.get_cost_and_usage(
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

    print("\nAWS COST REPORT")
    print("-" * 50)

    for day in response["ResultsByTime"]:
        print("\nDate:", day["TimePeriod"]["Start"])

        for service in day["Groups"]:
            service_name = service["Keys"][0]
            amount = service["Metrics"]["UnblendedCost"]["Amount"]
            currency = service["Metrics"]["UnblendedCost"]["Unit"]

            print(f"{service_name}: {amount} {currency}")

except ClientError as error:
    print("AWS API Error:", error)

