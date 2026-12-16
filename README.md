# foo-service-api

基于真实开源项目 [`visini/abstracting-fastapi-services`](https://github.com/visini/abstracting-fastapi-services) 的 fork 改造，用于展示后端工程能力：读懂源码、定位问题、做可验证的改进、编写集成测试、生成文档与压测数据。

- 上游作者：visini
- 上游许可证：MIT（见 `LICENSE`）
- 本仓库保留上游 MIT 许可与版权声明
- 上游的架构与接口形态归功于原作者

## 真实改造点

上游是服务层抽象示例，Foo 模型只有 description/public 字段，缺少端到端可运行的持久化与自动化测试。

具体改动：基于上游真实的 Foo(description) 字段构建可运行 SQLite 服务，加入分页、索引、集成测试与压测；服务分层思想归功于原作者。

## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
