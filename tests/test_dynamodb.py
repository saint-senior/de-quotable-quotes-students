from src.dynamodb_tasks import put_quote_in_db, get_quotes_by_author_from_db

existing_table = ddb_client.create_table(table_name)