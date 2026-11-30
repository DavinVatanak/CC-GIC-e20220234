# Cloud Lab 5 Submission — AWS Database Lab

- **Student name:** Davin Vatanak
- **Student ID:** e20220234
- **Learner Lab user name:** DAVIN_VATANAK
- **Date completed:** 27.11.26

---

## 1. Security Group Rules

`aws-database-options-security-group` with its inbound rules (SSH port 22, Custom TCP ports 8000 and 5173) and its outbound rule.

![Security group rules](images/01-security-group.png)

## 2. EC2 Instance Running

`aws-database-options-lab-instance` in the **Running** state with `aws-database-options-security-group` attached.

![EC2 instance running](images/02-ec2-running.png)

## 3. S3 Bucket

My `clab-imagestore-e20220234` bucket with its public access settings and bucket policy visible.

![S3 bucket permissions](images/03-s3-bucket.png)

## 4. RDS DB Instance

`aws-dbo-sql` with the status **Available** and its endpoint visible.

![RDS DB instance](images/04-rds-sql.png)

## 5. Aurora DB Status

The `aws-dbo-aurora` cluster with the status **Available** and its writer and reader endpoints visible.

![Aurora DB status](images/05-aurora-cluster.png)

## 6. DynamoDB Table

The `posts` table with the status **Active** and its partition key `post_id` visible.

![DynamoDB table](images/06-dynamodb-table.png)

## 7. Application Configuration and Testing

The EC2 instance terminal after `npm start`, showing that the application started.

![Application started in the terminal](images/07-app-start.png)

The application running in your browser at `http://<Public_IP_of_EC2>:5173`, with the address bar visible.

![Application in the browser](images/08-app-browser.png)

## 8. Final Infrastructure

One collage of the EC2 instance, security group, RDS and Aurora databases, and DynamoDB table. The S3 bucket permissions are shown separately in Section 3.

![Final infrastructure](images/09-final-infrastructure.png)

## 9. Signup and Sample Post

The signup or login page and a sample post you created.

![Signup and sample post](images/10-signup-post.png)

## Errors and troubleshooting (optional)

Screenshots of any error messages you met, and what you did about them.

---

## Questions

1. Signup writes to the Aurora **writer** endpoint and login reads from the **reader** endpoint. Your cluster has no Aurora Replica. Which instance answers the reader endpoint, and why does the application still work?

   The single Aurora DB instance answers both endpoints. With no Aurora Replica, the reader endpoint routes read requests to the available writer instance. The application still works because the writer instance supports both read and write operations, although this setup does not provide read scaling or replica failover.

2. A post is split between the `user_post` table in RDS and the `posts` table in DynamoDB. What does each one store, and how does `/get_posts` join them?

   RDS stores the post metadata: `id` and `username`. DynamoDB stores the post details: `post_id`, `title`, `content`, and optional `media` URL. The `id` in RDS matches `post_id` in DynamoDB. `/get_posts` reads every `id` and `username` from RDS, uses each `id` as the DynamoDB key, then adds the RDS username to the DynamoDB item before returning the combined post.

3. The post ID is the username followed by the time (`%H:%M:%S`). What happens if the same user publishes two posts in the same second, or on two different days at the same time?

   Two posts by the same user in the same second generate the same ID. The second insert violates the RDS primary-key constraint, so that post fails. Posts created on different days at the same time also generate the same ID because the ID contains only hours, minutes, and seconds; this can cause another collision. Including the full date and a unique value would prevent this problem.

4. Why does the post content go into DynamoDB instead of a SQL table, according to the lab's database design?

   The lab treats post details as flexible or variable data. Some posts may include media while others may not, and DynamoDB supports items with different attributes without requiring one fixed table schema. RDS is used for structured relationships and metadata, while DynamoDB stores the variable post content.

5. The `users` table stores the password exactly as the user typed it, and the S3 bucket allows anyone to read its objects. Name one risk of each choice.

   Plain-text passwords are exposed if the database is accessed or leaked, allowing attackers to log in as users and reuse passwords on other services. Public S3 object access can expose uploaded images or other media to anyone who knows or guesses the object URL. Production systems should hash passwords and restrict S3 access with least-privilege policies, private objects, and controlled URLs.

## Clean up

- [x] EC2 instance terminated and `aws-database-options-security-group` deleted.
- [x] RDS instance `aws-dbo-sql` and Aurora cluster `aws-dbo-aurora` deleted.
- [x] S3 bucket emptied and deleted.
- [x] DynamoDB table `posts` deleted.