# Security Policy

## Security Controls

This project follows AWS security best practices:

* IAM least privilege access
* Private SNS communication
* VPC network isolation
* No hardcoded credentials
* Infrastructure managed through CloudFormation

## Secrets Management

Do not store:

* AWS Access Keys
* AWS Secret Keys
* Database Passwords
* API Tokens

Use:

* AWS IAM Roles
* AWS Secrets Manager

## Reporting Vulnerabilities

Please report security issues privately to the repository owner.

## Disclaimer

This project is intended demonstration purposes.
