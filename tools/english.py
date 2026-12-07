"""Generate English pages and reciprocal language links. Run after build.py."""
from pathlib import Path
from html import escape
import re
root=Path(__file__).resolve().parents[1]
pairs=''' TEMPE, ARIZONA · 美国海外仓| TEMPE, ARIZONA · U.S. WAREHOUSING
ABOUT JIACHENG GLOBAL / 关于我们|ABOUT JIACHENG GLOBAL
BUILT AROUND YOUR BUSINESS / 客户场景|BUILT AROUND YOUR BUSINESS
CONTACT / 联系|CONTACT
DIRECT CONTACT / 直接联系|DIRECT CONTACT
Dock / 装卸月台|Dock
HOW IT WORKS / 服务流程|HOW IT WORKS
INSIDE THE WAREHOUSE / 仓库场景|INSIDE THE WAREHOUSE
LET’S TALK / 获取报价|LET’S TALK
LOCAL OPERATIONS / 本地运营|LOCAL OPERATIONS
OUR SERVICES / 服务|OUR SERVICES
OUR WAREHOUSE / 仓库|OUR WAREHOUSE
PLAN YOUR VISIT / 到仓安排|PLAN YOUR VISIT
VISIT / 到访|VISIT
WHO WE WORK WITH / 服务客户|WHO WE WORK WITH
Jiacheng Global Inc. 位于美国 Arizona 州 Tempe，为跨境卖家、品牌、工厂和美国企业提供仓储与履约支持。|Jiacheng Global Inc. provides warehousing and fulfillment support for sellers, brands, manufacturers and U.S. businesses from Tempe, Arizona.
Jiacheng Global Inc. 是一家位于美国 Arizona 州 Tempe 的海外仓与 Fulfillment 服务公司，为中国跨境电商卖家、出海品牌、中国工厂、独立站卖家及美国本地企业提供仓储与履约支持。|Jiacheng Global Inc. is a warehousing and fulfillment company based in Tempe, Arizona. We support cross-border e-commerce sellers, international brands, Chinese manufacturers, independent online stores and local U.S. businesses.
Jiacheng Global Tempe 仓库位置|Jiacheng Global warehouse location in Tempe
Jiacheng Global 位于 Tempe, Arizona，提供美国本地仓储、一件代发、退货处理、包装贴标、转运配送与卸柜支持。|Jiacheng Global provides U.S. warehousing, pick and pack, returns handling, labeling, forwarding and container unloading in Tempe, Arizona.
Jiacheng Global 官方蓝色 Logo|Jiacheng Global official blue logo
Jiacheng Global 首页|Jiacheng Global home
Jiacheng Global｜美国海外仓与一件代发｜Tempe, Arizona|Jiacheng Global | U.S. Warehousing & Fulfillment | Tempe, Arizona
Tempe, Arizona 仓库｜5,000 sqft｜Jiacheng Global|Tempe, Arizona Warehouse | 5,000 sqft | Jiacheng Global
关于 Jiacheng Global Inc.｜美国本地仓储与履约|About Jiacheng Global Inc. | U.S. Warehousing & Fulfillment
美国仓储、一件代发与退货处理｜Jiacheng Global|U.S. Warehousing, Fulfillment & Returns | Jiacheng Global
获取美国海外仓报价｜联系 Jiacheng Global|Request a Warehouse Quote | Contact Jiacheng Global
页面未找到｜Jiacheng Global|Page Not Found | Jiacheng Global
Pick & Pack、贴标|Pick, pack and label
Tempe, Arizona · 仓库外观|Tempe, Arizona · Warehouse exterior
[待填写]|[To be added]
[微信二维码|[WeChat QR code
待上传]|to be added]
sqft / 仓库面积|sqft / Warehouse space
一件代发|Order fulfillment
不同业务，|Different businesses.
业务|Your business,
中国品牌与工厂|Brands & manufacturers
中文沟通|Communication in Chinese
中文沟通需求。|Clear communication.
为中国跨境卖家、出海品牌及企业客户提供美国本地仓储、一件代发、退货处理与转运配送支持。|U.S. warehousing, order fulfillment, returns handling and forwarding for cross-border sellers, international brands and business customers.
为电商卖家、出海品牌、中国工厂与美国本地企业提供仓储与履约支持。|Warehousing and fulfillment support for online sellers, international brands, manufacturers and U.S. businesses.
为电商平台、Shopify 与独立站等销售场景衔接仓储与订单履约。|Warehousing and fulfillment support for marketplace sellers, Shopify merchants and independent online stores.
主要导航|Main navigation
主要销售平台（可多选）|Sales channels (select all that apply)
了解 Jiacheng Global 在美国 Tempe 提供的仓储、Pick & Pack、退货、包装贴标、转运配送及卸柜服务。|Explore warehousing, pick and pack, returns handling, labeling, forwarding and container unloading services in Tempe, Arizona.
了解我们的仓库|Explore our warehouse
了解我们的服务|Explore our services
了解服务 |Explore service 
从一次沟通开始。|starts with a conversation.
从本地仓储、订单拣货与打包，到贴标换标、退货处理、转运及尾程配送，我们围绕货物在美国的实际操作开展服务。您可以通过中文沟通需求，再根据货物情况确认具体安排。|Our services focus on the practical handling of goods in the U.S.: storage, picking and packing, labeling, returns, forwarding and last-mile shipping. Chinese-language communication is available, and specific arrangements are agreed based on your products and requirements.
从订单要求，到拣货打包。|From order instructions to picked and packed goods.
从货物入库，|From receiving
从这里开始。|starts here.
仓储、打包、退货与转运，可按业务需求组合。|Combine storage, packing, returns and forwarding around your business needs.
仓储、订单履约、退货、包装与转运。根据您的货物和实际业务，沟通具体服务组合。|Storage, fulfillment, returns, packaging and forwarding. We discuss the right mix of services for your products and operations.
仓储服务|Warehousing
仓库|Warehouse
仓库位于 Tempe, Arizona，地址与规模明确。|Our warehouse is in Tempe, Arizona, with a clearly stated address and size.
仓库内部|Warehouse interior
仓库地址|Warehouse address
仓库实拍待上传|Warehouse photo to be added
仓库当地时间 America/Phoenix|Local warehouse time · America/Phoenix
仓库当地时间 · America/Phoenix|Local warehouse time · America/Phoenix
仓库所在地|Warehouse location
仓库接收并完成入库操作|Goods are received and put into storage
仓库配有 1 Dock 与 Pallet Jack，卸货安排请提前联系确认。|The warehouse has one dock and a pallet jack. Please contact us in advance to confirm unloading arrangements.
休息|Closed
位于 Tempe, Arizona 的本地仓库。了解地址、设施和到仓安排，作为合作的第一步。|Our local warehouse in Tempe, Arizona. Review the address, facilities and receiving arrangements before getting started.
保持联系，|Your next conversation
信息尚未发送。请打开邮件客户端并点击发送；如果无法打开，可复制以下内容直接发邮件。|Your enquiry has not been sent. Open your email app and send it there, or copy the text below into an email.
先简单聊聊产品、库存与发货计划。暂时没有完整数据，也可以先说明当前情况。|Tell us about your products, inventory and shipping plans. If you do not have every detail yet, start with what you know.
公司名称（选填）|Company (optional)
公司或品牌名称|Company or brand name
共同的美国本地需求。|Shared U.S. operational needs.
关于我们|About us
其他|Other
具体对接方式与操作安排，以双方确认方案为准。|Order handoff and operational arrangements are subject to mutual agreement.
初次使用美国海外仓，也能快速理解货物如何流转。|A simple overview of how goods move through a U.S. warehouse.
到仓前，|Before your goods arrive,
到每一次交付。|to final delivery.
包装与贴标|Packaging & labeling
卸柜服务|Container unloading
告诉我们产品、库存与发货需求，一起确认适合的服务方案。|Share your products, inventory and shipping requirements so we can discuss suitable services.
告诉我们，|Tell us about
周一至周五|Monday–Friday
周一至周五 10:00–16:00|Mon–Fri 10:00 AM–4:00 PM
周六|Saturday
周六 11:00–13:00 · 周日休息|Sat 11:00 AM–1:00 PM · Sun closed
周日|Sunday
咨询这项服务 ↗|Ask about this service ↗
嘉宬远达|U.S. WAREHOUSING & FULFILLMENT
围绕产品、库存与发货要求，沟通具体操作。|Discuss specific handling needs for your products, stock and orders.
围绕货物在美国的实际操作，提供清楚、灵活的服务衔接。|Practical, flexible support for the way your goods move through the U.S.
在 Google Maps 中查看|View on Google Maps
在产品进入美国后，提供备货、包装贴标与本地转运等操作支持。|Support for stock storage, packaging, labeling and local forwarding after products arrive in the U.S.
在地图中查看 ↗|View on map ↗
在美国本地，|Based in the U.S.
在美国本地，为下一步做好准备。|Store locally. Prepare for what comes next.
填写后可整理询价内容，并使用您的邮件客户端发送至 |Prepare your enquiry below, then send it through your email app to 
复制内容|Copy enquiry
头程到仓|Ship to our warehouse
姓名 |Name 
存储区|Storage area
存放货物，衔接后续出库|Stock is stored ahead of outgoing orders
实拍更新后，可在这里查看仓库内部与各作业区域。|Photos of the interior and operating areas will be added here when available.
客户安排货物运往美国仓库|You arrange inbound freight to the U.S. warehouse
客户提供订单与发货要求|You provide orders and shipping instructions
客户收货|Customer receives goods
已确认的实际仓库面积|Confirmed warehouse size
平台名称用于说明客户销售场景，不表示官方合作或授权关系。|Platform names describe customer sales channels and do not imply an official partnership or authorization.
库存管理|Inventory storage
开始咨询|Start an enquiry
微信二维码待上传|WeChat QR code to be added
微信二维码确认后将在此更新。|The confirmed WeChat QR code will be added here.
微信号|WeChat ID
微信咨询|WeChat enquiry
微信（选填）|WeChat (optional)
您可以返回首页，或直接联系我们。|Return to the home page or contact us directly.
您的姓名|Your name
您的美国业务，|Your U.S. operations
您的美国仓储需求。|your U.S. warehouse needs.
成为业务稳步推进的一部分。|supports your next step.
我们关注货物到达美国之后，每一个具体的操作环节。|We focus on the practical details of handling your goods after they arrive in the U.S.
我们的仓库面积为 5,000 sqft，配有 1 Dock，并支持集装箱卸货与整柜拆柜。|Our 5,000 sqft warehouse has one dock and supports container unloading and devanning.
扎根美国本地，|Local operations.
打包区|Packing area
打开导航菜单|Open navigation menu
打开邮件客户端 ↗|Open email app ↗
托盘存储区|Pallet storage area
把到仓交接，落到具体操作。|Practical support for incoming containers.
把美国仓储需求，|U.S. warehouse support,
拣货打包|Pick & pack
按约定渠道安排配送|Goods ship through the agreed carrier
按需衔接|Services around your needs
换标、贴标、重新包装、拆箱及合箱。|Relabeling, labeling, repacking, unpacking and carton consolidation.
接收与存放货物，衔接入库、库存保管和后续出库安排。|Receiving and storing goods, with arrangements for putaway, stock holding and outbound handling.
接收退货，按双方确认的要求安排后续处理。|Receive returned goods and arrange next steps according to agreed instructions.
支持卸柜与整柜拆柜|Container unloading and devanning supported
支持集装箱卸货及整柜拆柜（Devanning）。|Container unloading and full container devanning are supported.
收货入库|Receive & store
收货区|Receiving area
整柜拆柜 / Devanning |Full container devanning 
整理询价邮件 |Prepare enquiry email 
更进一步。|moving forward.
服务|Services
本地仓储|Local warehouse
本地转运，以及 UPS、FedEx、USPS 等尾程渠道配送。|Local forwarding and last-mile shipping through channels such as UPS, FedEx and USPS.
查看 Jiacheng Global 5,000 sqft 美国仓库、1 Dock、卸柜能力、地址、地图及营业时间。|Explore Jiacheng Global’s 5,000 sqft U.S. warehouse, one dock, unloading capabilities, address, map and opening hours.
查看仓库|View warehouse
标签内容、包装材料与操作方式以双方确认要求为准。|Label content, packaging materials and handling methods are agreed before work begins.
根据客户提供的订单完成 Pick & Pack、贴标及发货操作。|Pick, pack, label and ship according to the orders and instructions you provide.
根据货物类型、数量及存放周期沟通仓储安排。|Storage arrangements depend on product type, quantity and storage period.
此版本不在网站上保存表单信息；内容由您在邮件客户端确认后发送。|This website does not store your form entries. Review and send the enquiry in your email app.
每一个作业区域，|A closer look
每一步，都有清楚的方向。|A clear path through each step.
海外仓合作，从了解真实的仓库开始。我们公开仓库地址与营业时间，并根据货物和操作需求沟通服务安排。|Start by getting to know the warehouse. Our address and hours are public, and we discuss service arrangements around your products and handling requirements.
清楚的仓储能力。|Clearly stated capabilities.
渠道发货|Carrier handoff
渠道选择、到仓安排与交接要求，根据实际业务需求沟通。|Carrier selection, receiving schedules and handoff requirements are discussed for each shipment.
独立站|Online stores
电话（选填）|Phone (optional)
留言 |Your requirements 
看得见的地点，清楚的合作起点。|A real location. A clear place to start.
真实的美国地点，|A real U.S. location.
立足 Tempe，衔接您的美国仓储与履约需求|Based in Tempe. Supporting your U.S. warehousing and fulfillment.
美国亚利桑那州本地仓库|Local warehouse in Arizona, U.S.
美国企业客户|U.S. businesses
美国本地仓储与履约支持|U.S. warehousing & fulfillment support
美国本地运营，从这里开始。|Your local U.S. operations start here.
美国电话|U.S. phone
联系 Jiacheng Global，沟通您的产品、库存、仓储与发货需求。Email：info@jiachengglobal.com。|Contact Jiacheng Global about your products, inventory, warehousing and shipping needs. Email info@jiachengglobal.com.
联系电话|Phone number
获取报价|Request a quote
营业时间：周一至周五 10:00–16:00；周六 11:00–13:00；周日休息。仓库当地时间。|Hours: Mon–Fri 10:00 AM–4:00 PM; Sat 11:00 AM–1:00 PM; Sun closed. Local warehouse time.
落实到每一个环节。|for every handling stage.
衔接您的业务需求。|Connected to your business.
衔接美国本地的运输环节。|Connect with local U.S. shipping channels.
订单确认|Confirm orders
让仓储与履约，|Warehousing and fulfillment that
让货物适应不同的交付需求。|Prepare goods for different delivery requirements.
让退回的货物，有清楚的下一步。|A clear next step for returned goods.
询价内容已整理|Your enquiry draft is ready
询价邮件内容|Enquiry email content
请先与我们联系。|please contact us first.
请直接发送邮件至 info@jiachengglobal.com 咨询。|Please email info@jiachengglobal.com directly.
请简单介绍产品类型、库存、预计订单或特殊需求。|Tell us about your product types, stock, expected orders or special handling needs.
货在美国，|Your goods in the U.S.
跨境电商卖家|Cross-border sellers
跳至正文|Skip to content
转运与配送|Forwarding & shipping
返回 Jiacheng Global 首页了解美国海外仓服务。|Return to Jiacheng Global to explore U.S. warehousing and fulfillment services.
返回首页|Back to home
这里还没有页面。|This page is not here.
连接不同销售场景。|Support across sales channels.
退货处理|Returns handling
送达美国消费者或企业|Delivered to a U.S. consumer or business
都服务于货物流转。|at each operating area.
重新包装、换标或转运等操作，根据具体货物逐项确认。|Repacking, relabeling, forwarding and other handling are confirmed for the specific goods involved.
集装箱卸货 |Container unloading 
面向本地企业与批发业务，沟通存储、B2B 发货及配送需求。|Discuss storage, B2B order dispatch and delivery needs for local businesses and wholesale operations.
面向独立站、电商卖家及 B2B 客户，具体订单对接方式提前确认。|For online stores, marketplace sellers and B2B customers. Order handoff methods are confirmed in advance.
首页|Home'''
translations=dict(line.split('|',1) for line in pairs.splitlines())
for label in ['仓储服务','一件代发','退货处理','包装与贴标','转运与配送','卸柜服务']:
 translations[label+' ↗']=translations[label]+' ↗'
translations.update({'美国本地备货': 'Local stock storage', '收货、入库与货物存放。': 'Receiving, putaway and storage.', '按订单拣货发货': 'From order to dispatch', '拣货、打包、贴标与发货。': 'Pick, pack, label and ship.', '退回货物接收': 'Receive returned goods', '接收退货，按约定安排后续操作。': 'Receive returns. Handle next steps as agreed.', '按需调整包装': 'Packaging to your requirements', '换标、重包装、拆箱与合箱。': 'Relabel, repack, unpack and consolidate.', '美国本地衔接': 'Local U.S. forwarding', '本地转运及 UPS / FedEx / USPS 发货。': 'Local forwarding and UPS / FedEx / USPS shipping.', '支持整柜拆柜': 'Full container devanning', '集装箱卸货与整柜拆柜。': 'Container unloading and devanning.', '收货与入库': 'Receiving & putaway', '货物存放': 'Goods storage', '后续出库衔接': 'Outbound handling', '订单贴标': 'Order labeling', '渠道发货': 'Carrier dispatch', '退货接收': 'Returns receiving', '后续操作确认': 'Agree on next steps', '按约定处理': 'Handle as instructed', '贴标与换标': 'Label & relabel', '重新包装': 'Repacking', '拆箱与合箱': 'Unpack & consolidate', '美国本地转运': 'Local U.S. forwarding', '按需求选择渠道': 'Carrier selection as needed', '集装箱卸货': 'Container unloading', '整柜拆柜 / Devanning': 'Full container devanning', '具体操作与到仓安排，请提前沟通确认。': 'Please confirm handling requirements and arrival arrangements in advance.', '美国本地仓储、一件代发与退货转运。': 'U.S. warehousing, fulfillment, returns and forwarding.', '服务跨境卖家、出海品牌及企业客户。': 'For online sellers, international brands and businesses.', 'Tempe, Arizona · 中文沟通': 'Tempe, Arizona · Chinese-language support', '仓库位于 ': 'Based in ', '。': '.', '从仓储到发货，按业务需求衔接。': 'Storage and shipping around your business needs.', '地址公开，规模明确。': 'A stated address and warehouse size.', '产品、库存与订单，直接沟通。': 'Discuss products, inventory and orders directly.', '仓储、打包、退货与转运。': 'Storage, packing, returns and forwarding.', '客户安排头程运输': 'You arrange inbound freight', '接收并入库': 'Receive and store', '客户提供订单': 'You provide orders', '按约定渠道发出': 'Ship via the agreed carrier', '美国消费者或企业': 'U.S. consumers or businesses', '电商卖家 · 出海品牌 · 中国工厂 · 美国企业': 'Online sellers · International brands · Manufacturers · U.S. businesses', '告诉我们产品与发货需求，沟通服务方案。': 'Tell us your products and shipping needs. Let’s discuss a plan.', '六类服务，衔接货物在美国的主要操作。': 'Six services for your U.S. warehouse operations.', '仓储、履约与转运，让货物衔接下一步。': 'Storage, fulfillment and forwarding for your next step.', ' 位于美国 ': ' is based in ', '，提供本地仓储与订单履约服务。': ', providing local warehousing and order fulfillment.', '服务跨境卖家、出海品牌、中国工厂与美国企业。': 'For cross-border sellers, international brands, manufacturers and U.S. businesses. ', '支持中文沟通': 'Chinese-language support available', '支持集装箱卸货与整柜拆柜。': 'Container unloading and devanning supported.', '电商平台、Shopify 与独立站履约。': 'Fulfillment for marketplaces, Shopify and online stores.', '美国备货、包装贴标与本地转运。': 'U.S. stock storage, packaging, labeling and forwarding.', '本地仓储、B2B 发货与配送。': 'Local storage, B2B dispatch and delivery.', '产品、库存、发货计划，简单说明即可。': 'A brief overview of your products, inventory and shipping plans is enough.', '填写需求后，使用邮件客户端发送至 ': 'Prepare your enquiry, then use your email app to send it to ', '需在邮件客户端点击发送。': 'Send the enquiry from your email app. ', '网站不保存表单信息。': 'This website does not store your entries.', '尚未发送。': 'Not sent yet. ', '请打开邮件客户端发送，或复制内容后发邮件。': 'Open your email app to send, or copy the text into an email.', '二维码待确认。': 'QR code awaiting confirmation.'})
translations.update({'库内低层货架、纸箱与通道': 'Low shelving, cartons and an aisle inside the warehouse', '仓库实拍': 'Warehouse footage', '仓库地面堆放的货物纸箱': 'Cartons stacked on the warehouse floor', '库内纸箱存放区 · 实拍': 'Carton storage area · Actual footage', '库内纸箱堆放区域': 'Carton stacking area inside the warehouse', '仓库实拍视频': 'Inside our warehouse', '纸箱存放区 · 实拍': 'Carton storage · Actual footage', '货架与通道 · 实拍': 'Shelving and aisle · Actual footage', '托盘、纸箱与货架配图': 'Illustrative image of a pallet, cartons and shelving', '宣传册配图 · 仓储场景示意': 'Brochure image · Illustrative warehouse scene'})
translations.update({'低层货架与纸箱的仓储场景示意':'Illustration of low shelving and cartons', 'AI 生成 · 仓储场景示意':'AI-generated · Illustrative warehouse scene'})
translations.update({
 '小型仓库内的低层货架、纸箱与通道': 'Low shelving, cartons and an aisle in a compact warehouse',
 '白墙仓储区内整齐堆放的纸箱': 'Stacked cartons in a storage area with white walls',
})
# Translate text nodes and user-facing attributes without touching URLs or code.
from html.parser import HTMLParser
class Translate(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.out=[]
 def handle_starttag(self,tag,attrs):
  result=[]
  for k,v in attrs:
   if v is not None:
    if k in ['content','alt','title','placeholder','aria-label','value']:v=translations.get(v,v)
    if tag=='html' and k=='lang':v='en'
    if tag=='meta' and k=='content' and dict(attrs).get('property')=='og:locale':v='en_US'
    if k in ('src','href','poster') and v.startswith('assets/'):v='../'+v
   result.append(k if v is None else k+'="'+escape(v,quote=True)+'"')
  self.out.append('<'+tag+(' '+ ' '.join(result) if result else '')+'>')
 def handle_endtag(self,t):self.out.append('</'+t+'>')
 def handle_data(self,t):self.out.append(escape(translations.get(t,t),quote=False))
 def handle_entityref(self,n):self.out.append('&'+n+';')
 def handle_charref(self,n):self.out.append('&#'+n+';')
 def handle_decl(self,d):self.out.append('<!'+d+'>')
(root/'en').mkdir(exist_ok=True)
for file in root.glob('*.html'):
 cn=file.read_text()
 # Replace either the original label or a previously generated picker (idempotent).
 cn=re.sub(r'<span class="language".*?</span>',f'<span class="language"><span lang="zh-Hans" aria-current="true">中文</span><span aria-hidden="true"> / </span><a href="en/{file.name}" lang="en" hreflang="en">English</a></span>',cn)
 # Existing picker requires removal before re-running build, so build.py is the source.
 cn=cn.replace('</head>',f'<link rel="alternate" hreflang="zh-Hans" href="{file.name}"><link rel="alternate" hreflang="en" href="en/{file.name}"></head>')
 parser=Translate();parser.feed(cn);en=''.join(parser.out)
 # Set reciprocal language links after translation.
 en=re.sub(r'<span class="language">.*?</span><span aria-hidden="true"> / </span><a[^>]*>English</a></span>',f'<span class="language"><a href="../{file.name}" lang="zh-Hans" hreflang="zh-Hans">中文</a><span aria-hidden="true"> / </span><span lang="en" aria-current="true">English</span></span>',en)
 en=en.replace('href="en/'+file.name+'"','href="'+file.name+'"')
 en=en.replace('hreflang="zh-Hans" href="'+file.name+'"','hreflang="zh-Hans" href="../'+file.name+'"')
 file.write_text(cn)
 (root/'en'/file.name).write_text(en)
print('Generated English pages and language links')
