import os

from neo4j import GraphDatabase

# Neo4j connection parameters
# Make sure Neo4j Desktop is running with a local DBMS started
neo4j_uri = os.environ.get('NEO4J_URI', 'bolt://localhost:7687')
neo4j_user = os.environ.get('NEO4J_USER', 'neo4j')
neo4j_password = os.environ.get('NEO4J_PASSWORD', 'testpass')


def clear_database() -> None:
    with GraphDatabase.driver(neo4j_uri, auth=(neo4j_user, neo4j_password)) as driver:
        driver.verify_connectivity()

        with driver.session() as session:
            session.run('MATCH (n) DETACH DELETE n').consume()


# 删除全部的数据库内容（节点和关系）
if __name__ == '__main__':
    clear_database()
    print('Deleted all nodes and relationships.')
