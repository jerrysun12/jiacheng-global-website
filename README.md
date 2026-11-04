# Jiacheng Global — GitHub 网站试作版

2026-11-03。中英文静态五页网站，沿用用户已确认的正式蓝色 Logo 和公司信息。没有依赖安装、数据库或客户后台。英文首页为 `en/index.html`，也可通过导航中的 English 进入。

## 先看网站

双击 `index.html` 可以查看页面。完整本地预览：在本文件夹打开终端，运行 `python3 -m http.server 8765`，再访问 http://localhost:8765 。

## GitHub 的“仓库”是什么

这是一个存放网站文件的线上项目文件夹，不是实体仓库。你可以把它叫做 `jiacheng-global-website`。

1. 登录 GitHub，点右上角 `+` → `New repository`。
2. 填写名称 `jiacheng-global-website`。免费 GitHub Pages 通常需选 Public（公开）；公开意味着网站源码也可被查看，不要上传密码、客户资料、报价表或公司内部文件。
3. 创建好之后，把仓库网页链接发给我，并在当前 GitHub 连接中允许访问这个项目。当前项目为 https://github.com/jerrysun12/jiacheng-global-website 。
4. 如果自行上传：只上传本文件夹里的网站内容。不要把项目上层的宣传册、Excel 报价表或其他公司文件整批上传。

## 仅用于试作的 GitHub Pages 发布配置

已附 `.github/workflows/pages.yml`。文件进入 `main` 分支后，仓库 `Settings → Pages → Source` 选择 `GitHub Actions`，再查看 `Actions` 中的发布结果。工作流不运行 Python，也不需要安装 npm 依赖；HTML 已生成。

GitHub 官方对 Pages 商业用途有明确限制。当前是代码与展示试作，不能把试作成功理解为 GitHub 已许可公司正式商业官网用途。正式上线应先确认适用条款或采用允许该用途的托管服务；这些静态文件可以迁移，无需重写页面。

官方来源：
- https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages
- https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages

## 页面与维护

| 文件 | 页面 |
|---|---|
| index.html | 首页 |
| services.html | 服务 |
| warehouse.html | 仓库与地图 |
| about.html | 关于我们 |
| contact.html | 获取报价 |
| 404.html | 找不到页面 |
| assets/style.css | 颜色、字体、响应式布局 |
| assets/site.js | 手机菜单、询价邮件整理、复制 |
| assets/logo.png | 原始蓝色正式 Logo |
| tools/build.py | 重新生成中文及英文页面 |

建议修改 `tools/build.py` 中的文案，再运行 `python3 tools/build.py`，避免公共导航、页脚分散修改遗漏。英文翻译集中保存在 `tools/english.py`。也可直接修改 HTML，但再次生成会覆盖这些直接修改。

中文使用系统字体，无外部字体请求。中文页面位于根目录，英文页面位于 `en/`；两种语言的导航中均有中文 / English 切换，链接指向当前页面的另一语言版本，手机端在菜单内操作。英文表单、邮件草稿与菜单状态也已本地化。网站不会根据浏览器语言自动跳转。

## 询价表单的实际行为

**这不是服务器收件表单。** GitHub Pages 本身没有收件后端。本版填写后整理邮件内容，用户再在自己的邮件客户端确认并发送。

- 姓名、Email、留言必填，平台多选；字段有真实 label，电话为 tel，邮箱为 email。
- “整理询价邮件”只生成草稿，明确提示“信息尚未发送”。
- 提供“打开邮件客户端”和“复制内容”两个入口；没有把打开邮件软件当作已发送成功。
- 网站不上传或保存这些表单内容，没有 localStorage 或分析追踪脚本。
- 若需要网页内直接提交并自动发往 info@jiachengglobal.com，需要确认并接入表单服务，再做送达测试。当前没有向任何新表单平台传送客户信息。

## 素材与真实信息

地址：2618 W 1st ST, STE 20, Tempe, AZ 85281。面积 5,000 sqft，1 Dock；支持 Pallet Jack、集装箱卸货和整柜拆柜。

营业时间按仓库当地 America/Phoenix：周一至周五 10:00–16:00，周六 11:00–13:00，周日休息。

仓库图片区是明确标注的图形占位，不是仓库照片。提供真实照片后，将对应 `photo-slot` 内部换为图片并添加真实 alt，保留外层布局。微信二维码和美国电话仍待确认。没有采用宣传册中未重新确认的电话、旧地址、面积或业务能力；没有读取或使用现有报价 Excel。

地图使用 Google Maps 地址嵌入，提供外部地址链接；实际定位及中国网络下的可用性需在浏览器核对。

## SEO 与域名

各页面已有独立 Title、Description、H1、中文语言、Logo Alt、Open Graph、favicon 和 Apple Touch Icon。现已按 GitHub 项目预览地址 https://jerrysun12.github.io/jiacheng-global-website/ 配置 Canonical、分享图片绝对地址和站点地图；自有域名仍未确认。

取得真实公开 URL 后运行：

`python3 tools/configure_seo.py https://实际网站域名/`

若是 GitHub 项目子目录地址，要包含完整子目录。该命令生成绝对 Canonical、og:url、og:image、sitemap.xml 和 robots.txt。再次运行 build.py 后需重新执行该命令。

GoDaddy 域名未修改。域名确定后应先根据真实 GitHub Pages 设置和官方记录要求列出 DNS 变更，再操作；保留 MX、SPF、DKIM、DMARC 等邮件记录。

## 已完成的检查与限制

已运行 `python3 tools/check.py`：十二页 HTML（中英文各六页） 的内部文件链接、锚点、重复 ID、单一 H1/Title/Description、页面语言及图片 Alt 检查通过。JavaScript `node --check` 通过。本机 HTTP 首页与 CSS/JS/Logo 资源实际返回成功。

CSS 包含桌面、平板、手机断点，移动菜单有 aria-expanded、Esc 关闭和焦点回退；减少动画偏好受支持。**本轮浏览器控制技能文件缺失，未完成自动截图和真实浏览器交互验收，不能据此声称所有手机尺寸已通过。** 仍需实际检查 320/390/810/1200px、微信浏览器、地图、邮件客户端和二维码。

本次已获用户授权向 jerrysun12/jiacheng-global-website 上传网站，并附 GitHub Pages 自动发布配置。发布是否成功以 Actions 结果与实际网页为准；未修改 Framer 或 GoDaddy。

2026-11-03 双语更新：中英文对应链接、内部锚点、十二页标题/描述/H1/语言检查通过；英文页面除中文切换标签外无残留中文正文。仍未完成真实浏览器交互及手机截图验收。

2026-11-03 阅读体验更新：中英文文案精简，服务页改为每类三个操作要点，统一操作确认说明；首页与 About 缩短重复介绍，地点、公司名称与仓库事实用重点字突出。保留表单实际发送方式与平台非官方合作说明。
