# Cloud Lab 7 Submission — API Gateway and DynamoDB

Copy this template to `cc-lab-YOUR_ID/lab7/README.md` in your own repository. Follow [the instructions](lab7-instruction.md). Put your screenshots in `lab7/images/` and your three scripts in `lab7/`.

- **Student name:** Davin Vatanak
- **Student ID:** e20220234
- **Learner Lab user name:** DAVIN Vatanak
- **Date completed:** December 17, 2026 17-12-26

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?

   DynamoDB primary key use two parts in this table: `Name` partition key and `Color` sort key. The full key is both values together. So `Apple + Red` and `Apple + Green` are different items, even same `Name`.

2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.

   API Gateway GET is for client request, but DynamoDB `GetItem` action use HTTP POST. The mapping template changes the GET request into JSON body for DynamoDB, then DynamoDB can find the item by key.

3. What does a mapping template do? Use your GET template as the example: where does each value come from?

   Mapping template changes request data into format that DynamoDB needs. In my GET template, `TableName` is fixed as `Fruits`. `Name` value comes from path parameter `name`, like `Apple`. `Color` value comes from query string `color`, like `Red`. These values become DynamoDB key attributes with type `S` for string.

4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?

   API Gateway request was not able to find correct item because `Color` is required part of DynamoDB key. When color was missing, mapping template made empty or null value for `Color`. DynamoDB returned validation error, so request did not return fruit item.

5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

   Advantage: it is simple and cheaper because no server or Lambda code need to run. API Gateway can call DynamoDB directly.

   Limit: logic is limited to mapping templates. For more complex validation, processing, or business logic, direct integration is harder and Lambda or another backend is needed.

## Problems and how I solved them (optional)

First, GET request returned error because `color` was missing. In API Gateway test, I entered the query value wrong. I changed it to `color=Red`, then the mapping made correct `Color` key.

Next, POST request returned null for `TableName` and `Item`. The POST mapping template was missing. I added `application/json` template and deployed API again to stage `v1`. After this, `Grapes / Green / Sour` was added successfully.

## AI note (optional)

AI suggested checking the API Gateway mapping template when DynamoDB returned null key errors. I checked the API Gateway execution log and confirmed the request body had correct `TableName`, `Key`, `Name`, and `Color` values.

## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.