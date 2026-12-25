# Cloud Lab 9 Submission — Amazon ECS

This is the Lab 9 submission report. Follow the lab instructions. Put screenshots in `lab9/images/` and application files in `lab9/app/`.

- **Student name:** Davin Vatanak
- **Student ID:** e2022034
- **Learner Lab user name:** DAVIN_VATANAK
- **Build environment used:** EC2 instance
- **Date completed:** 2026-12-25

---

## 1. Image in ECR

![ECR repository with the latest image](images/01-ecr-image.png)

## 2. Target group health

![Two healthy targets](images/02-target-health.png)

## 3. ECS service

![ecs-demo-service with 2 running tasks](images/03-ecs-service.png)

## 4. Load balancer

![ecs-demo-alb details](images/04-load-balancer.png)

## 5–6. Application in two Availability Zones

![Zone us-east-1a](images/05-app-zone-a.png)

![Zone us-east-1b](images/06-app-zone-b.png)

## Application files

- [app/app.py](app/app.py)
- [app/Dockerfile](app/Dockerfile)

---

## Questions

1. Put these in the order they happen and say what each does: `docker push`, `docker build`, `docker login`, `docker tag`.

   Order is `docker login`, `docker build`, `docker tag`, then `docker push`. First, `docker login` gives Docker permission to access ECR. Next, `docker build` makes the Docker image on local EC2 machine. Then, `docker tag` gives the image the ECR repository name. Last, `docker push` uploads the image to ECR.

2. What is the difference between the ECR **repository**, the ECS **task definition**, a **task** and the ECS **service**?

   ECR repository is storage place for Docker images. Task definition is like a plan or template. It tells ECS which image, port, CPU, memory, and roles to use. A task is one running copy made from the task definition. ECS service keeps the needed number of tasks running. If one task stop, service starts another task and also connects tasks to the load balancer.

3. `ecs-task-sg` allows port 5000 only from `alb-sg`. What would happen if you opened `http://<task-public-IP>:5000` directly in your browser? Why is this rule safer than allowing port 5000 from anywhere?

   The request will be blocked, even if task has a public IP, because `ecs-task-sg` only accepts port 5000 traffic from `alb-sg`. User must access the public load balancer instead. This is safer because tasks are not open directly to all internet traffic. Only the load balancer can send request to the containers.

4. Why must the target group use the target type **IP addresses** for Fargate tasks?

   Fargate task runs with its own network interface and its own IP address. There is no EC2 host instance for the load balancer to use. Therefore, target group must register the task IP address and send traffic directly to task port 5000.

5. Stop one of the two tasks in the console (optional). What does the service do, and why?

   The service notices one task is missing and starts a replacement task. After some time, running tasks become two again. It does this because desired count is 2. This gives self-healing and helps keep application available when one task stops.

## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [x] ECS service and cluster deleted.
- [x] Load balancer and target group deleted.
- [x] Cloud9 environment (or EC2 build instance) deleted.
- [x] ECR repository deleted.
- [x] Security groups `ecs-task-sg` and `alb-sg` deleted.