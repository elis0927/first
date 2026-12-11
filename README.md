![ci](https://github.com/elis0927/first/actions/
workflows/test.yml/badge.svg)
# 接口自动化测试练习

基于 Python requests + pytest 的接口自动化测试项目，覆盖公开 API 的正常、边界、异常、会话与登录态场景，测试数据与代码分离。

## 技术栈

- Python 3.13
- requests 2.32
- pytest 9.2

## 目录结构

- test_first.py：公共 API 用例与登录失败参数化用例
- test_secure.py：登录态下的鉴权用例
- conftest.py：pytest fixture，提供已登录的 session
- data/login_fails.json：登录失败用例数据
-  test_httpbin.py：补充用例

## 运行

    pip install -r requirements.txt
    pytest -v

## 用例覆盖

- test_hitokoto：状态码 200，返回类型正确
- test_bad_category：非法参数返回 400，错误信息非空，数据为空
- test_post_echo：JSON 提交后回显字段正确，form 为空
- test_session_cookie：Session 自动携带 Cookie
- test_login_flow：登录成功跳转 /secure，页面包含欢迎语
- test_login_fails：用户名错误、密码错误分别返回对应提示
- test_secure_page、test_secure_area_title：登录态访问 /secure 的鉴权行为
- test_httpbin.py：状态码、鉴权、重定向、超时、回显等接口用例

## 数据驱动

登录失败用例的数据放在 data/login_fails.json，新增一行数据即新增一条用例，无需修改代码。

## 后续计划

- 接入 Allure 生成测试报告
- 接入 GitHub Actions 实现提交即跑
- 用例扩充至 30 条以上