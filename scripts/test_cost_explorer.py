
import boto3
from botocore.exceptions import ClientError, BotoCoreError

try:
    print("Connecting to AWS Cost Explorer...")

    session = boto3.Session(
        profile_name="cloudfinops",
        region_name="us-east-1"
    )

    ce = session.client("ce")

    response = ce.get_cost_and_usage(
        TimePeriod={
            "Start": "2026-11-01",
            "End": "2026-11-29"
        },
        Granularity="MONTHLY",
        Metrics=["UnblendedCost"]
    )

    print("\nSUCCESS: Cost Explorer API connected!")

    for result in response["ResultsByTime"]:
        amount = result["Total"]["UnblendedCost"]["Amount"]
        currency = result["Total"]["UnblendedCost"]["Unit"]

        print("Total AWS Cost:", amount, currency)

except ClientError as e:
    print("AWS API ERROR:", e.response["Error"]["Code"])
    print(e.response["Error"]["Message"])

except BotoCoreError as e:
    print("CONNECTION ERROR:", e)
