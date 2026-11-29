
import boto3
from botocore.exceptions import BotoCoreError, ClientError

try:
    # Create AWS session
    session = boto3.Session(
        profile_name="cloudfinops",
        region_name="us-east-1"
    )

    # Connect to AWS Security Token Service
    sts = session.client("sts")

    # Retrieve AWS account information
    response = sts.get_caller_identity()

    print("AWS connection successful!")
    print("Account ID:", response["Account"])
    print("User ARN:", response["Arn"])

except (BotoCoreError, ClientError) as error:
    print("AWS connection failed:", error)
