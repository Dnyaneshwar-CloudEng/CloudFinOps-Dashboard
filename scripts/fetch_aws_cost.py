
import boto3
from datetime import date, timedelta
from decimal import Decimal
from botocore.exceptions import ClientError, BotoCoreError


def fetch_aws_costs():

    print("\n===================================")
    print("       CLOUDFINOPS COST REPORT")
    print("===================================")

    try:
        # 1. Create AWS session
        session = boto3.Session(
            profile_name="cloudfinops",
            region_name="us-east-1"
        )

        # 2. Connect to AWS Cost Explorer
        ce = session.client("ce")

        # 3. Set date range (previous 30 days)
        end_date = date.today()
        start_date = end_date - timedelta(days=30)

        print(f"\nStart Date: {start_date}")
        print(f"End Date:   {end_date}")
        print("\nFetching AWS billing data...")

        # 4. Prepare API request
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

        # 5. Collect results, including additional pages
        results = []

        while True:
            response = ce.get_cost_and_usage(**params)

            results.extend(response["ResultsByTime"])

            next_token = response.get("NextPageToken")

            if not next_token:
                break

            params["NextPageToken"] = next_token

        # 6. Process service-wise costs
        service_totals = {}
        currency = None
        overall_total = Decimal("0")

        print("\nDAILY AWS COST DETAILS")
        print("-----------------------------------")

        for day in results:

            daily_total = Decimal("0")

            print("\nDate:", day["TimePeriod"]["Start"])

            for group in day.get("Groups", []):

                service_name = group["Keys"][0]

                cost_data = group["Metrics"]["UnblendedCost"]

                amount = Decimal(cost_data["Amount"])
                currency = cost_data["Unit"]

                daily_total += amount
                overall_total += amount

                service_totals[service_name] = (
                    service_totals.get(
                        service_name, Decimal("0")
                    ) + amount
                )

                print(
                    f"{service_name}: "
                    f"{amount:.8f} {currency}"
                )

            print(f"Daily Total: {daily_total:.8f}")

        # 7. Display overall summary
        print("\n===================================")
        print("       COST SUMMARY")
        print("===================================")

        print(
            f"\nTotal AWS Cost: "
            f"{overall_total:.8f} {currency or 'N/A'}"
        )

        print("\nSERVICE-WISE COST SUMMARY")
        print("-----------------------------------")

        sorted_services = sorted(
            service_totals.items(),
            key=lambda item: item[1],
            reverse=True
        )

        for service, cost in sorted_services:
            print(f"{service}: {cost:.8f} {currency}")

        print("\nCost collection completed successfully!")

        return service_totals

    except ClientError as error:

        print("\nAWS API ERROR:")
        print(error.response["Error"]["Code"])
        print(error.response["Error"]["Message"])

    except BotoCoreError as error:

        print("\nAWS CONNECTION ERROR:", error)

    except Exception as error:

        print("\nUNEXPECTED ERROR:", error)


if __name__ == "__main__":
    fetch_aws_costs()

