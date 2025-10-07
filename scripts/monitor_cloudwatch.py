#!/usr/bin/env python3
import argparse
import boto3
import os
from datetime import datetime

parser = argparse.ArgumentParser()
parser.add_argument('--status', required=True)
parser.add_argument('--job', required=True)
args = parser.parse_args()

cw = boto3.client('cloudwatch')
metric_value = 1 if args.status.lower() == 'success' else 0

cw.put_metric_data(
    Namespace='NotebookScheduler',
    MetricData=[
        {
            'MetricName': 'NotebookRunSuccess',
            'Dimensions': [{'Name': 'Job', 'Value': args.job}],
            'Timestamp': datetime.utcnow(),
            'Value': metric_value,
            'Unit': 'Count'
        }
    ]
)

if metric_value == 0 and os.environ.get('SNS_TOPIC_ARN'):
    sns = boto3.client('sns')
    sns.publish(
        TopicArn=os.environ['SNS_TOPIC_ARN'],
        Subject=f'Notebook job failed: {args.job}',
        Message=f'Job {args.job} reported status {args.status} at {datetime.utcnow().isoformat()}'
    )
