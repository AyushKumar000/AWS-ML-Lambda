import json
import boto3

runtime = boto3.client("sagemaker-runtime")

ENDPOINT_NAME = "sagemaker-xgboost-2026-03-23-14-04-27-500"

def lambda_handler(event, context):

    try:
        body = json.loads(event.get("body", "{}"))
        features = body.get("data", "")

        if not features:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "No input data provided"})
            }

        response = runtime.invoke_endpoint(
            EndpointName=ENDPOINT_NAME,
            ContentType="text/csv",
            Body=features
        )

        result = response["Body"].read().decode()
        prediction = int(float(result))

        labels = ["Setosa", "Versicolor", "Virginica"]

        return {
            "statusCode": 200,
            "body": json.dumps({
                "prediction": labels[prediction]
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }