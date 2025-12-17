import os
import uuid
import time
import ydb
import json

def get_config():
    endpoint = os.getenv("endpoint")
    database = os.getenv("database")
    credentials = ydb.construct_credentials_from_environ()
    return ydb.DriverConfig(endpoint, database, credentials=credentials)


def execute(query, params):
    with ydb.Driver(get_config()) as driver:
        try:
            driver.wait(timeout=5)
        except TimeoutError:
            print("Connect failed to YDB")
            print("Last reported errors by discovery:")
            print(driver.discovery_debug_details())
            return None

        session = driver.table_client.session().create()
        prepared_query = session.prepare(query)

        return session.transaction(ydb.SerializableReadWrite()).execute(
            prepared_query,
            params,
            commit_tx=True
        )

def insert(email, name, comment):
    query = """
    DECLARE $id AS Utf8;
    DECLARE $email AS Utf8;
    DECLARE $name AS Utf8;
    DECLARE $comment AS Utf8;
    DECLARE $created_at AS Uint64;
    UPSERT INTO messages (id, email, name, comment, created_at) VALUES ($id, $email, $name, $comment, $created_at);
    """
    params = {
        "$id": str(uuid.uuid4()),
        "$email": email,
        "$name": name,
        "$comment": comment,
        "$created_at": int(time.time())
    }

    execute(query, params)

def get():
    query = """
    SELECT email, name, comment, created_at FROM messages ORDER BY created_at DESC LIMIT 10;
    """
    result = []
    for i in execute(query, {})[0].rows:
        result.append({"email": i.email, "name": i.name, "comment": i.comment, "created_at": i.created_at})
    return result

def handler(event, context):
    data = json.loads(event.get("body"))
    url = data["path"]
    if url:
        if url[-1] == '?':
            url = url[:-1]
        
        if url == '/api/getMessages' and data['httpMethod'] == 'GET':
            result = {
                'messages': get(),
                'backend_version': os.getenv("backend")
            }
            return {"statusCode": 200, "headers": {'Content-Type': 'application/json'}, "body": json.dumps(result)}
        elif url == '/api/uploadMessage' and data['httpMethod'] == 'POST':
            form = json.loads(data["body"])
            insert(form.get("email"), form.get("name"), form.get("comment"))
            return {"statusCode": 200, "headers": {'Content-Type': 'application/json'}, "body": "{}"}

    return {"statusCode": 404, "headers": {'Content-Type': 'application/json'}, "body": "{}"}