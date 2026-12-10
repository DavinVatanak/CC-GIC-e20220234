# Cloud Lab 6 Submission — S3 Events with AWS Lambda

Copy this template to `cc-lab-YOUR_ID/lab6/README.md` in your own repository. Follow [the instructions](lab6-instruction.md). Put your screenshots in `lab6/images/` and your function code in `lab6/lambda_function.py`.

- **Student name:** Davin Vatanak
- **Student ID:** e20220234
- **Learner Lab user name:** DAVIN_VATANAK
- **Bucket name:** my-bucket-444077418443
- **Date completed:** 10.12.26

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

Which files did you upload, and which folders did the function create?

I uploaded `image1.png`. The function organized it under the `png/` prefix, so its new object key was `png/image1.png`, as shown in the screenshot. S3 displays this prefix as a folder.

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

1. Describe, step by step, what happens from the moment you click **Upload** until the log line appears in CloudWatch. Name each AWS service involved.

   1. I click **Upload**, and Amazon S3 stores the file as an object in my bucket.
   2. S3 generates an `s3:ObjectCreated:Put` event. The bucket's event notification invokes AWS Lambda and passes the bucket name and object key to the function.
   3. Lambda runs the Python handler using the permissions of the IAM execution role `LabRole`.
   4. The handler identifies the file extension and uses S3 to copy the object to the matching prefix, such as `png/image1.png`, then deletes the original object to complete the move.
   5. The function prints a log message. Lambda sends its output and execution logs to Amazon CloudWatch Logs, where I can view them in the function's log group.

   Reference: [Processing S3 events with Lambda](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html).

2. Why was the trigger limited to **PUT** events? What would happen with **All object create events**?

   The trigger listens for `ObjectCreated:Put` so that an uploaded object starts the function, but the function's `CopyObject` operation does not trigger it again. **All object create events** also includes `ObjectCreated:Copy`, so copying a file into its type folder would invoke the function again. Without a guard that skips already organized objects, this could cause repeated processing or a recursive invocation loop, extra charges, and errors. A PUT-only trigger does not cover uploads completed through multipart upload, which have a separate event type.

   References: [S3 event types](https://docs.aws.amazon.com/AmazonS3/latest/API/API_LambdaFunctionConfiguration.html) and [Lambda S3 trigger considerations](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html).

3. The function uses `LabRole`. Which two permissions does this role need for the function to work?

   The role needs two groups of permissions:

   - **S3 object access:** `s3:GetObject` to read the source for copying, `s3:PutObject` to write the destination, and `s3:DeleteObject` to remove the original after the copy succeeds.
   - **CloudWatch Logs access:** `logs:CreateLogGroup`, `logs:CreateLogStream`, and `logs:PutLogEvents` to create and write the function's logs.

   Separately, S3 needs permission to invoke the function through the Lambda function's resource-based policy.

   References: [S3 copy permissions](https://repost.aws/knowledge-center/lambda-copy-s3-files) and [Lambda permissions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-permissions.html).

4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?

   AWS Lambda runs my code on infrastructure managed by AWS. AWS provisions the execution environment and handles scaling, so I do not manage a server. For this on-demand Lambda function, charges are based on the number of requests and execution duration, with duration cost depending on the memory allocated. S3 storage and requests, plus CloudWatch Logs ingestion and storage, can also incur charges. Applicable free-tier allowances or Learner Lab credits may cover this lab's usage.

   Reference: [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing/).

## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [x] Lambda function deleted.
- [x] S3 bucket emptied and deleted.
