# 数据库 ER 图

基于真实模型（`app/db.py`），字段对应上游 `visini/abstracting-fastapi-services`。

```
foos
  id          INTEGER  PK
  description  String(255) NOT NULL
  created_date DATETIME NOT NULL   (FastAPI 版)
```

| 字段 | 类型 | 约束 | 来源 |
| --- | --- | --- | --- |
| description | String(255) | NOT NULL | 上游模型 |
