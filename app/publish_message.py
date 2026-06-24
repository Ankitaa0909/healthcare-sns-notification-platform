import boto3

sns = boto3.client('sns')

response = sns.publish(
TopicArn='YOUR-SNS-TOPIC-ARN',
Message='Patient report available securely.',
Subject='Healthcare Notification'
)

print(response)
