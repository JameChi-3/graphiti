# 


## 安装

### Docker build


```shell
cd /home/cjw/source/graphiti

export OPENAI_API_KEY="sk-123456"
export NEO4J_PASSWORD="testpass"
export GRAPHITI_VERSION="0.32.1"

docker compose build \
  --build-arg GRAPHITI_VERSION="$GRAPHITI_VERSION" \
  --build-arg BUILD_DATE="$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  --build-arg VCS_REF="$(git rev-parse HEAD)" \
  graph

docker compose up graph
```

## 这里的程序情况