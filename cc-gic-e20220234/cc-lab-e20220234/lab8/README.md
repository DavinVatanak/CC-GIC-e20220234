# Cloud Lab 8 Submission — Cost Estimation

Copy this template to `cc-lab-YOUR_ID/lab8/README.md` in your own repository. Follow [the instructions](lab8-instruction.md). Put your screenshots in `lab8/images/` and your CSV export in `lab8/estimate.csv`.

- **Student name:** Davin Vatanak
- **Student ID:** e20220234
- **Date completed:** 2026-12-24
- **Public estimate link:** https://calculator.aws/#/estimate?id=466b30f10a75913b5f3ddb298db9e756a6ce70b5
- **CSV export:** [estimate.csv](estimate.csv)

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | 51.47 | 617.64 |
| Amazon EC2 | 32.19 | 386.31 |
| Amazon RDS for MySQL | 285.07 | 3420.84 |
| **Total** | **368.73** | **4424.76** |

## 5. CSV export

![CSV export](images/05-csv-export.png)

## 6. Shared link

![Share dialog](images/06-share-link.png)

---

## Questions

1. Which service costs the most in your estimate? Give one reason from its configuration.

Amazon RDS for MySQL costs the most. It costs about **285.07 USD per month**. The main reason is I selected a **db.m6g.large** database with **Multi-AZ** deployment and 100 GB storage. Multi-AZ use extra database instance for high availability, so the price is higher.

2. Change the RDS deployment from **Multi-AZ** to **Single-AZ** (do not save it in your shared estimate). How does the RDS cost change, and what do you lose by choosing Single-AZ?

With Single-AZ, the RDS cost changes from **285.07 USD per month** to **162.61 USD per month**. It is cheaper because only one database instance runs. We lose the standby database and automatic failover. If one Availability Zone has problem, database can have downtime. Multi-AZ costs more but give better availability.

3. The EC2 workload uses **Daily spike traffic** (1 instance, 2 at peak). Why is this cheaper than running 2 instances all the time?

Daily spike traffic is cheaper because normally only 1 EC2 instance is running. The second instance run only during peak time. If 2 instances run all day and all month, we pay for both instances full time. This workload use less instance hours, so cost is lower while application can still handle busy time.

4. Why is it useful to estimate the cost of an architecture **before** deploying it?

Cost estimation help us know the expected AWS bill before we create resources. We can compare different instance types, storage and deployment options. It also help find expensive settings early and avoid unexpected bill. This make planning the architecture and budget easier.

## AI note (optional)

AI helped me check the AWS settings and organize the answers. I checked the settings with the AWS Pricing Calculator and CSV export before using them in this report.