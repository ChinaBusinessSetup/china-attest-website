ChinaAttest V70 — English Only

唯一基准：ChinaAttest-Website-Source-V69-Hangzhou-Links-Byline.zip
完整解压后，在项目目录运行：
python3 -m http.server 8765 --directory dist
打开 http://localhost:8765/

维护构建（Python 3.9+）：
python3 -m pip install -r requirements.txt
python3 scripts/build-english.py
python3 scripts/check-english.py
python3 scripts/check-guides-pagination.py
python3 scripts/check-discovery.py

英文 URL、正文、SEO 元数据、联系入口和资源沿用 V69。
网站不再提供语言切换或自动语言跳转。构建只生成英文内容。
博客搜索需通过 HTTP 预览运行，直接 file:// 打开时浏览器可能阻止 JSON 请求。
指南卡片维护 scripts/guides-source.html；城市文章维护 scripts/*-guide-source.html。
正常构建会校验 V69 英文内容基线。以后有意修改正文或 SEO 时，审阅后同步更新 scripts/english-baseline.json；共享资源变更同步更新 asset-baseline.json。不要为消除失败而直接重建基线。
联系表单的真实投递依赖原有第三方服务和网络；本次未发送真实咨询。
托管目录仍是 dist，未发布或修改线上网站。
完整修改与测试记录见 V70-CHANGE-REPORT.txt。
