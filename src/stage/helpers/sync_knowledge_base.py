import time
import boto3


def sync_knowledge_base():
    """
    Sync knowledge base with S3 data files.

    Starts an ingestion job to sync the Bedrock Knowledge Base with files in S3.
    Monitors the job until completion and reports the final status.

    Returns:
        bool: True if sync completed successfully, False otherwise
    """
    # Get parameters
    ssm = boto3.client("ssm")
    bedrock = boto3.client("bedrock-agent")
    s3 = boto3.client("s3")

    account_id = boto3.client("sts").get_caller_identity()["Account"]
    region = boto3.Session().region_name

    kb_id = ssm.get_parameter(Name=f"/{account_id}-{region}/kb/knowledge-base-id")[
        "Parameter"
    ]["Value"]
    ds_id = ssm.get_parameter(Name=f"/{account_id}-{region}/kb/data-source-id")[
        "Parameter"
    ]["Value"]

    # Get file names from S3 bucket
    bucket_name = f"{account_id}-{region}-kb-data-bucket"
    s3_objects = s3.list_objects_v2(Bucket=bucket_name)
    file_names = [obj["Key"] for obj in s3_objects.get("Contents", [])]

    # Start sync job
    response = bedrock.start_ingestion_job(
        knowledgeBaseId=kb_id, dataSourceId=ds_id, description="Quick sync"
    )

    job_id = response["ingestionJob"]["ingestionJobId"]
    print("Bedrock knowledge base sync job started, ingesting the data files from s3")

    # Monitor until complete
    while True:
        job = bedrock.get_ingestion_job(
            knowledgeBaseId=kb_id, dataSourceId=ds_id, ingestionJobId=job_id
        )["ingestionJob"]

        status = job["status"]

        if status in ["COMPLETE", "FAILED"]:
            break

        time.sleep(10)

    # Print final result
    if status == "COMPLETE":
        file_count = job.get("statistics", {}).get("numberOfDocumentsScanned", 0)
        files_list = ", ".join(file_names)
        print(
            f"Bedrock knowledge base sync job completed Successfully, ingested {file_count} files"
        )
        print(f"Files ingested: {files_list}")
        return True
    else:
        print(f"Bedrock knowledge base sync job failed with status: {status}")
        return False