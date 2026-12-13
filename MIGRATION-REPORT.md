# Current Final City URL Mapping — 2026-12-14

The final city URL format is:

`{city}-police-clearance-certificate-for-foreigners.html`

All previous guide.html URL formats are historical and have been superseded.

This table is derived from the current scripts/city-url-migration.json. The mapping configuration is unchanged. Both historical URL generations are retained below for traceability; neither is a current publication URL.
The final policy is no 301, 302, JavaScript or Meta Refresh redirects. Old URLs must return genuine 404 or 410 after deployment. Earlier 301 plans and online test results below are historical, not current requirements.
Historical production test data: archive/PRODUCTION-301-RESULTS-HISTORICAL.json.
Current project cleanup/build evidence: ../PROJECT-CLEANUP-REPORT.txt.

## Final URL Mapping (Current)

| City | Original historical URL | Intermediate historical URL | Current final URL |
|---|---|---|---|
| Beijing | /guide-police-beijing.html | /beijing-police-clearance-certificate-guide.html | /beijing-police-clearance-certificate-for-foreigners.html |
| Changsha | /guide-police-changsha.html | /changsha-police-clearance-certificate-guide.html | /changsha-police-clearance-certificate-for-foreigners.html |
| Chengdu | /guide-police-chengdu.html | /chengdu-police-clearance-certificate-guide.html | /chengdu-police-clearance-certificate-for-foreigners.html |
| Chongqing | /guide-police-chongqing.html | /chongqing-police-clearance-certificate-guide.html | /chongqing-police-clearance-certificate-for-foreigners.html |
| Dalian | /guide-police-dalian.html | /dalian-police-clearance-certificate-guide.html | /dalian-police-clearance-certificate-for-foreigners.html |
| Guangzhou | /guide-police-guangzhou.html | /guangzhou-police-clearance-certificate-guide.html | /guangzhou-police-clearance-certificate-for-foreigners.html |
| Hangzhou | /guide-police-hangzhou.html | /hangzhou-police-clearance-certificate-guide.html | /hangzhou-police-clearance-certificate-for-foreigners.html |
| Huizhou | /guide-police-huizhou.html | /huizhou-police-clearance-certificate-guide.html | /huizhou-police-clearance-certificate-for-foreigners.html |
| Sanya | /guide-police-sanya.html | /sanya-police-clearance-certificate-guide.html | /sanya-police-clearance-certificate-for-foreigners.html |
| Shanghai | /guide-police-shanghai.html | /shanghai-police-clearance-certificate-guide.html | /shanghai-police-clearance-certificate-for-foreigners.html |
| Shenyang | /guide-police-shenyang.html | /shenyang-police-clearance-certificate-guide.html | /shenyang-police-clearance-certificate-for-foreigners.html |
| Shenzhen | /guide-police-shenzhen.html | /shenzhen-police-clearance-certificate-guide.html | /shenzhen-police-clearance-certificate-for-foreigners.html |
| Suzhou | /guide-police-suzhou.html | /suzhou-police-clearance-certificate-guide.html | /suzhou-police-clearance-certificate-for-foreigners.html |
| Tianjin | /guide-police-tianjin.html | /tianjin-police-clearance-certificate-guide.html | /tianjin-police-clearance-certificate-for-foreigners.html |
| Wuhan | /guide-police-wuhan.html | /wuhan-police-clearance-certificate-guide.html | /wuhan-police-clearance-certificate-for-foreigners.html |
| Xiamen | /guide-police-xiamen.html | /xiamen-police-clearance-certificate-guide.html | /xiamen-police-clearance-certificate-for-foreigners.html |

---

# Historical Migration Report (Original Text Unchanged Below)

# China Attest 16城市 URL + SEO 执行报告

代码与本地验收完成；线上发布及 HTTP 301 尚未完成，不宣称整体任务完成。

## 部署与301
原包仅有 `.openai/hosting.json` 指向 dist 的静态托管配置；没有服务器/CDN规则或可用凭据，也不能据此断言平台支持或不支持自定义301。未修改线上站点。`deployment/nginx-city-redirects.conf` 提供16条精确匹配规则，仅适用于已有 Nginx 的对应 HTTPS server 块；不能作为当前静态平台已生效的规则。没有生成旧200页面、JS跳转或Meta Refresh。2026-12-13（Asia/Shanghai）线上实测：16个旧URL全部HTTP 200、无Location；16个新URL全部HTTP 404，0/16通过301验收。线上逐条检查结果见 PRODUCTION-301-RESULTS.json；本地 HTTP 200 结果单独记录。

## URL 映射
|城市|旧URL|新URL|
|---|---|---|
|Beijing|/guide-police-beijing.html|/beijing-police-clearance-certificate-guide.html|
|Changsha|/guide-police-changsha.html|/changsha-police-clearance-certificate-guide.html|
|Chengdu|/guide-police-chengdu.html|/chengdu-police-clearance-certificate-guide.html|
|Chongqing|/guide-police-chongqing.html|/chongqing-police-clearance-certificate-guide.html|
|Dalian|/guide-police-dalian.html|/dalian-police-clearance-certificate-guide.html|
|Guangzhou|/guide-police-guangzhou.html|/guangzhou-police-clearance-certificate-guide.html|
|Hangzhou|/guide-police-hangzhou.html|/hangzhou-police-clearance-certificate-guide.html|
|Huizhou|/guide-police-huizhou.html|/huizhou-police-clearance-certificate-guide.html|
|Sanya|/guide-police-sanya.html|/sanya-police-clearance-certificate-guide.html|
|Shanghai|/guide-police-shanghai.html|/shanghai-police-clearance-certificate-guide.html|
|Shenyang|/guide-police-shenyang.html|/shenyang-police-clearance-certificate-guide.html|
|Shenzhen|/guide-police-shenzhen.html|/shenzhen-police-clearance-certificate-guide.html|
|Suzhou|/guide-police-suzhou.html|/suzhou-police-clearance-certificate-guide.html|
|Tianjin|/guide-police-tianjin.html|/tianjin-police-clearance-certificate-guide.html|
|Wuhan|/guide-police-wuhan.html|/wuhan-police-clearance-certificate-guide.html|
|Xiamen|/guide-police-xiamen.html|/xiamen-police-clearance-certificate-guide.html|

## 各城市SEO及关键词审计
采用补充指令的最新要求，为各城市分别编写140–165字符 Description。Title/H1保持统一模板。Title长度约62–65字符，按城市长度自然变化。五大核心关键词均逐城进入规划，不向正文插词。覆盖统计为忽略大小写的连续短语匹配，不把语义相关误报为精确覆盖。SEO元数据与正文覆盖分别报告。

### Beijing
- Title：Beijing Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Beijing Police Clearance Certificate as a Foreigner
- Description（142字符）：Learn about Beijing police clearance certificate guide for foreigners: eligibility, passport records, application procedures and notarization.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Beijing Police Clearance Certificate|已自然覆盖|保持原文|
|Beijing Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Beijing|未覆盖|需要未来内容授权后才能优化|
|Beijing Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Changsha
- Title：Changsha Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Changsha Police Clearance Certificate as a Foreigner
- Description（146字符）：Learn about Changsha police clearance certificate guide for foreigners: residence registration, required documents, applications and notarization.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Changsha Police Clearance Certificate|已自然覆盖|保持原文|
|Changsha Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Changsha|未覆盖|需要未来内容授权后才能优化|
|Changsha Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Chengdu
- Title：Chengdu Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Chengdu Police Clearance Certificate as a Foreigner
- Description（143字符）：Learn about Chengdu police clearance certificate guide for foreigners: eligibility, current application procedures, documents and notarization.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Chengdu Police Clearance Certificate|已自然覆盖|保持原文|
|Chengdu Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Chengdu|未覆盖|需要未来内容授权后才能优化|
|Chengdu Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Chongqing
- Title：Chongqing Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Chongqing Police Clearance Certificate as a Foreigner
- Description（140字符）：Chongqing police clearance certificate guide for foreigners: practical eligibility considerations, documents, applications and notarization.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Chongqing Police Clearance Certificate|已自然覆盖|保持原文|
|Chongqing Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Chongqing|未覆盖|需要未来内容授权后才能优化|
|Chongqing Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Dalian
- Title：Dalian Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Dalian Police Clearance Certificate as a Foreigner
- Description（147字符）：Learn about Dalian police clearance certificate guide for foreigners: notary and police visits, required documents and overseas use for use abroad.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Dalian Police Clearance Certificate|已自然覆盖|保持原文|
|Dalian Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Dalian|未覆盖|需要未来内容授权后才能优化|
|Dalian Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Guangzhou
- Title：Guangzhou Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Guangzhou Police Clearance Certificate as a Foreigner
- Description（141字符）：Learn about Guangzhou police clearance certificate guide for foreigners: Guangdong rules, residence registration, documents and notarization.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Guangzhou Police Clearance Certificate|已自然覆盖|保持原文|
|Guangzhou Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Guangzhou|未覆盖|需要未来内容授权后才能优化|
|Guangzhou Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Hangzhou
- Title：Hangzhou Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Hangzhou Police Clearance Certificate as a Foreigner
- Description（151字符）：Learn about Hangzhou police clearance certificate guide for foreigners: Zhejiang requirements, authorization documents and notarization for use abroad.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Hangzhou Police Clearance Certificate|已自然覆盖|保持原文|
|Hangzhou Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Hangzhou|未覆盖|需要未来内容授权后才能优化|
|Hangzhou Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Huizhou
- Title：Huizhou Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Huizhou Police Clearance Certificate as a Foreigner
- Description（142字符）：Learn about Huizhou police clearance certificate guide for foreigners: residence permits, registration records, applications and notarization.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Huizhou Police Clearance Certificate|已自然覆盖|保持原文|
|Huizhou Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Huizhou|未覆盖|需要未来内容授权后才能优化|
|Huizhou Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Sanya
- Title：Sanya Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Sanya Police Clearance Certificate as a Foreigner
- Description（148字符）：Learn about Sanya police clearance certificate guide for foreigners: eligibility considerations, required documents and overseas use for use abroad.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Sanya Police Clearance Certificate|已自然覆盖|保持原文|
|Sanya Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Sanya|未覆盖|需要未来内容授权后才能优化|
|Sanya Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Shanghai
- Title：Shanghai Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Shanghai Police Clearance Certificate as a Foreigner
- Description（145字符）：Learn about Shanghai police clearance certificate guide for foreigners: eligibility, application documents, procedures and overseas notarization.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Shanghai Police Clearance Certificate|已自然覆盖|保持原文|
|Shanghai Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Shanghai|未覆盖|需要未来内容授权后才能优化|
|Shanghai Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Shenyang
- Title：Shenyang Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Shenyang Police Clearance Certificate as a Foreigner
- Description（147字符）：Learn about Shenyang police clearance certificate guide for foreigners: residence requirements, required documents and notarization for use abroad.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Shenyang Police Clearance Certificate|已自然覆盖|保持原文|
|Shenyang Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Shenyang|未覆盖|需要未来内容授权后才能优化|
|Shenyang Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Shenzhen
- Title：Shenzhen Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Shenzhen Police Clearance Certificate as a Foreigner
- Description（145字符）：Learn about Shenzhen police clearance certificate guide for foreigners: eligibility, residence registration, required documents and notarization.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Shenzhen Police Clearance Certificate|已自然覆盖|保持原文|
|Shenzhen Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Shenzhen|未覆盖|需要未来内容授权后才能优化|
|Shenzhen Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Suzhou
- Title：Suzhou Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Suzhou Police Clearance Certificate as a Foreigner
- Description（143字符）：Learn about Suzhou police clearance certificate guide for foreigners: application requirements, supporting documents and overseas notarization.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Suzhou Police Clearance Certificate|已自然覆盖|保持原文|
|Suzhou Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Suzhou|未覆盖|需要未来内容授权后才能优化|
|Suzhou Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Tianjin
- Title：Tianjin Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Tianjin Police Clearance Certificate as a Foreigner
- Description（147字符）：Learn about Tianjin police clearance certificate guide for foreigners: district application authorities, documents and notarization for use abroad.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Tianjin Police Clearance Certificate|已自然覆盖|保持原文|
|Tianjin Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Tianjin|未覆盖|需要未来内容授权后才能优化|
|Tianjin Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Wuhan
- Title：Wuhan Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Wuhan Police Clearance Certificate as a Foreigner
- Description（150字符）：Learn about Wuhan police clearance certificate guide for foreigners: residence permits, residence duration, documents and notarization for use abroad.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Wuhan Police Clearance Certificate|已自然覆盖|保持原文|
|Wuhan Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Wuhan|未覆盖|需要未来内容授权后才能优化|
|Wuhan Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

### Xiamen
- Title：Xiamen Police Clearance Certificate for Foreigners | China Attest
- H1：How to Obtain a Xiamen Police Clearance Certificate as a Foreigner
- Description（152字符）：Learn about Xiamen police clearance certificate guide for foreigners: application rules, required documents, procedures and notarization for use abroad.
- Title/H1/Description/Canonical/Article：检查通过；正文保护：源文件与发布文件均通过。
|关键词|正文覆盖|下一步|
|---|---|---|
|Xiamen Police Clearance Certificate|已自然覆盖|保持原文|
|Xiamen Police Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate|已自然覆盖|保持原文|
|China Certificate of No Criminal Record|未覆盖|需要未来内容授权后才能优化|
|Police Clearance for Foreigners in China|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Criminal Record Certificate|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Requirements|未覆盖|需要未来内容授权后才能优化|
|Foreigners Applying for a Police Certificate in China|未覆盖|需要未来内容授权后才能优化|
|China Police Clearance Application|已自然覆盖|保持原文|
|China Police Certificate for Overseas Applicants|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization|未覆盖|需要未来内容授权后才能优化|
|How to Get a China Police Certificate|未覆盖|需要未来内容授权后才能优化|
|How to Get a Police Clearance Certificate in Xiamen|未覆盖|需要未来内容授权后才能优化|
|Xiamen Police Certificate for Foreigners|未覆盖|需要未来内容授权后才能优化|
|How to Obtain a China Police Certificate as a Foreigner|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Application Requirements|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate from Overseas|未覆盖|需要未来内容授权后才能优化|
|Required Documents for China Police Clearance|未覆盖|需要未来内容授权后才能优化|
|China Certificate of No Criminal Record for Foreigners|未覆盖|需要未来内容授权后才能优化|
|China Police Certificate Notarization and Apostille|未覆盖|需要未来内容授权后才能优化|
图片ALT与锚文本原样记录于 city-seo-keywords.json，未执行关键词替换。未来可评估缺口及H2/H3相关主题，必须先获得正文修改授权。

## 正文、Other Cities及资源保护
16篇修改前的规范化DOM快照及SHA-256保存在 scripts/city-content-protection.json。对比排除 head 与唯一H1，城市链接地址先按同一映射规范化；其他body节点、文本、属性、顺序、图片、ALT、锚文本全部比较。原有check-english继续覆盖head和Schema。Other Cities文件与原包逐字节一致，共享CSS/JS/图片哈希一致。

## 构建、Sitemap与内部链接
build-english.py直接按新文件名生成16篇。新增shenzhen-guide-source.html来自原始发布文件，以补足原包缺失的源文件。构建和发现脚本、目录卡片和数据链接已同步。Sitemap仍有31个URL，16条一对一替换，其余条目保留；Other Cities仍在。卡片标题、摘要和顺序未修改。重新构建后，21项离线Python检查全部通过；16个本地新URL返回200。

## 基线更新
仅对旧基线中的城市路径、授权Title/H1/Description和Article字段及内部城市URL引用作转换；未从当前页面整体重建基线。原有正文断言保留。目录页面的SHA仅因16条href变化而更新，资产基线未修改。新增独立DOM保护检查。

## 自动化检查
完整原始输出见 MIGRATION-TEST-RESULTS.txt。check-contact.cjs属于额外浏览器依赖的历史检查，本次未执行；共享JS字节检查通过。线上检查独立记录，不计入离线通过数。

## 修改的源文件与配置
- sitemap.xml
- scripts/check-shenyang.py
- scripts/shanghai-guide-source.html
- scripts/hangzhou-guide-source.html
- scripts/changsha-guide-source.html
- scripts/check-chengdu.py
- scripts/check-xiamen.py
- scripts/shenyang-guide-source.html
- scripts/breadcrumb-schema-baseline.json
- scripts/check-hangzhou.py
- scripts/check-dalian.py
- scripts/dalian-guide-source.html
- scripts/chengdu-guide-source.html
- scripts/guides-source.html
- scripts/check-beijing.py
- scripts/sanya-guide-source.html
- scripts/check-shenzhen.py
- scripts/chongqing-guide-source.html
- scripts/huizhou-guide-source.html
- scripts/xiamen-guide-source.html
- scripts/english-baseline.json
- scripts/wuhan-guide-source.html
- scripts/check-huizhou.py
- scripts/check-shanghai.py
- scripts/check-chongqing.py
- scripts/check-suzhou.py
- scripts/guangzhou-guide-source.html
- scripts/check-wuhan.py
- scripts/suzhou-guide-source.html
- scripts/english-only-pages.json
- scripts/check-sanya.py
- scripts/breadcrumb-pages.json
- scripts/check-changsha.py
- scripts/check-tianjin.py
- scripts/tianjin-guide-source.html
- scripts/build-english.py
- scripts/check-guangzhou.py
- scripts/beijing-guide-source.html

## 修改的发布文件
- dist/blog-city-guides-page-2.html
- dist/blog.html
- dist/blog-page-2.html
- dist/sitemap.xml
- dist/how-to-police-certificate.html
- dist/guides-data.json
- dist/blog-city-guides.html

## 新增文件
- LOCAL-HTTP-RESULTS.json
- MIGRATION-TEST-RESULTS.txt
- ORIGINAL-FILE-HASHES.json
- PRODUCTION-301-RESULTS.json
- dist/guangzhou-police-clearance-certificate-guide.html
- dist/xiamen-police-clearance-certificate-guide.html
- dist/dalian-police-clearance-certificate-guide.html
- dist/huizhou-police-clearance-certificate-guide.html
- dist/shanghai-police-clearance-certificate-guide.html
- dist/shenzhen-police-clearance-certificate-guide.html
- dist/tianjin-police-clearance-certificate-guide.html
- dist/changsha-police-clearance-certificate-guide.html
- dist/shenyang-police-clearance-certificate-guide.html
- dist/suzhou-police-clearance-certificate-guide.html
- dist/chongqing-police-clearance-certificate-guide.html
- dist/hangzhou-police-clearance-certificate-guide.html
- dist/beijing-police-clearance-certificate-guide.html
- dist/wuhan-police-clearance-certificate-guide.html
- dist/chengdu-police-clearance-certificate-guide.html
- dist/sanya-police-clearance-certificate-guide.html
- deployment/nginx-city-redirects.conf
- scripts/shenzhen-guide-source.html
- scripts/city-url-migration.json
- scripts/city-seo-keywords.json
- scripts/check-city-migration.py
- scripts/check-production-city-redirects.py
- scripts/city-content-protection.json

## 删除的旧发布文件
- dist/guide-police-guangzhou.html
- dist/guide-police-beijing.html
- dist/guide-police-hangzhou.html
- dist/guide-police-shenyang.html
- dist/guide-police-chongqing.html
- dist/guide-police-xiamen.html
- dist/guide-police-shanghai.html
- dist/guide-police-tianjin.html
- dist/guide-police-shenzhen.html
- dist/guide-police-sanya.html
- dist/guide-police-chengdu.html
- dist/guide-police-wuhan.html
- dist/guide-police-dalian.html
- dist/guide-police-changsha.html
- dist/guide-police-huizhou.html
- dist/guide-police-suzhou.html

## 未完成事项
1. 需要实际托管平台支持的服务器/CDN规则入口，才能应用并确认16条真正301。所附Nginx规则尚未部署。
2. 本地200验证不能证明生产新页面200；线上结果以独立报告为准。
3. 不确定当前静态平台是否支持重定向，未伪造平台能力或把配置方案视作成功。

正常 build-english.py 已串接 check-city-migration.py，后续构建将自动验证原始正文DOM及迁移契约。历史 V70 报告与测试文件保留原样，本次结果以 MIGRATION-* 文件为准。
