# 25FinalJobMatch · 知聘 AI 人岗匹配

一个 Django 招聘网站原型：输入岗位要求与简历，查看匹配分、匹配亮点和待核实项。**本仓库是考后整理/重建的可运行交付，不代表考试期间已提交或已运行；请按实际情况向老师说明。**

## 技术栈
- Python 3.10+、Django 5、Django Templates
- 可选 OpenAI-compatible Chat Completions API（通过环境变量配置）
- pytest-django、pylint-django、black

## 本地启动
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate ; macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```
访问 http://127.0.0.1:8000/index/ 。不配置 API 时页面标注“演示模式”，使用透明的词项重合度启发式结果；不能把它称作 AI 推理。

## 配置真实模型接口（可选）
设置 `AI_API_URL`（接口 base URL，例如 `https://example.com/v1`）、`AI_API_KEY`、`AI_MODEL`。程序请求 `{AI_API_URL}/chat/completions`。密钥只从环境变量读取，切勿提交到仓库。线上部署还需设置 `DJANGO_SECRET_KEY`、`DJANGO_DEBUG=0`、`DJANGO_ALLOWED_HOSTS`。发送真实简历前先征得授权并脱敏。

## 工程命令
```bash
make install
make test
make lint
make format
make run
```
Windows 若未安装 make，可直接运行 `python -m pytest`、`python -m black finaljobmatch jobmatch` 等命令。

## 目录
- `finaljobmatch/` Django 项目设置、URL、WSGI
- `jobmatch/` 匹配页面、视图、模型调用与本地演示逻辑、测试
- `deploy/nginx.conf` Nginx 反向代理示例
- `docs/实验报告模板.md` 需要按真实操作补充的报告模板

## 云主机部署（Ubuntu 示例）
1. 在云主机安装 Python、pip、Nginx、Git；克隆本仓库。创建 `.venv`，安装 `requirements.txt`。
2. 设置随机 `DJANGO_SECRET_KEY`、`DJANGO_DEBUG=0`、`DJANGO_ALLOWED_HOSTS=你的公网IP`；绝不要把密钥写进 Git。
3. 先在终端运行 `python manage.py check` 与 `python manage.py runserver 127.0.0.1:8000` 验证。生产环境建议加 Gunicorn（需按服务器实际情况安装并更新依赖），由 systemd 管理；当前示例配置假设 Gunicorn 监听 `127.0.0.1:8000`。
4. 将 `deploy/nginx.conf` 按域名/IP调整后放入 Nginx sites-enabled，`sudo nginx -t` 后 reload；云平台安全组开放 80 端口。
5. 重启服务后，用公网 IP 实测 `/index/`。截图应在实际部署与测试后获取，不要把本地结果描述成线上验证。

> 安全：本 demo 不存储表单，但输入会送到你配置的模型服务；演示环境请使用虚构/脱敏数据。AI 输出不应自动决定录用。