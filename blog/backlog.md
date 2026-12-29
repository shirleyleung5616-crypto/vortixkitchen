# Vortix Kitchen 博客内容待写清单（Backlog）

> 规则：每篇只写一个痛点，3 min read，英文，问题导向 + 利他思维（帮客户避坑/省钱/不被扣柜）。
> 新增一篇 = 往 `blog/build_blog.py` 的 `ARTICLES` 列表追加一个 dict → 重跑 `python blog/build_blog.py` → 周一自动化部署 + IndexNow。
> 目标：客户在 Google / ChatGPT 搜「痛点 + 怎么解决」时，我们的文章被推荐 → 读 → 发 WhatsApp/邮件询盘。

## 已上线（明细见下，数量随下架/新增浮动）
- **Returns**：pain-dead-on-arrival / pain-cracked-glass / pain-slow-heating
- **Reliability**：pain-igbt-overheat / pain-dusty-fan / pain-voltage-spike / **pain-cooling-fans** / **pain-insect-proof**
- **Customs**：**pain-kazakhstan-eac**（认证类仅保留此 1 篇，其余删除；pain-wrong-plug 已于 2026-12-19 经雪姐批准删除——长期未被 Google 收录、NEUTRAL/零展示，页面及全站相关链接已清除）
- **Buying**：article-induction-vs-infrared / article-product-showcase / article-cookware-magnetism / article-switch-from-gas / **pain-oem-brand** / ~~pain-safe-payment（已下架删除）~~ / **pain-voltage-frequency** / **pain-moq-container-loading** / **pain-oem-vs-odm** / **pain-production-scheduling** / **pain-spare-parts-pool** / **pain-commercial-vs-home** / **pain-high-altitude** / **pain-commercial-power** / **pain-induction-cookware-myth** / **pain-bom-substitution** / **pain-warranty-math** / **pain-season-timing** / **pain-generator-power** / **pain-cold-climate** / **pain-induction-vs-lpg-cost** / **pain-private-label-mixup** / **pain-radiation-fear** / **pain-reorder-stockout** / **pain-retail-demo-fail** / **article-half-bridge-single-vs-dual**（2026-12-03 雪姐指定发布） / **article-market-fit-stocking**（2026-12-04 雪姐指定方向发布） / **article-retail-packaging-sell**（2026-12-07 雪姐从待审草稿中批准发布）

## 待写池（按主题分组；2026-09-05 起每日自动化每天 10:00 取第一个未勾选项上线，一天 1 篇）

### A. 清关合规（国家细分）— ⛔ 雪姐 2026-08-27 明确：认证/清关合规类一律不写（无关痛痒、废话），本组取消
- [x] 肯尼亚 KEBS / PVoC（原 pain-kenya-pvoc：2026-08-27 雪姐判定废话，已删除下架）
- [x] 哈萨克斯坦 / 欧亚经济联盟 EAC 认证（TR CU）（已上线：pain-kazakhstan-eac；认证类仅保留此篇）
- 以下取消，不再写：乌兹别克斯坦+东南亚 SNI/SIRIM/TISI、南非 NRCS/SABS、各国插头电压速查表

### B. OEM/ODM 与品牌化
- [x] 首批 MOQ 怎么定 + 20/40 尺柜能装多少台（已上线：pain-moq-container-loading）
- [x] 贴牌(OEM) vs 自有模具(ODM)：成本与风险对比（已上线：pain-oem-vs-odm）
- [x] 生产周期与产能：大单如何排产不拖期（已上线：pain-production-scheduling）

### C. 采购与信任
- [x] ~~如何安全付给中国工厂（定金比例 / 验厂 / 验货）~~（pain-safe-payment：雪姐判定付款条款不用写，已下架删除）
- [x] ~~出货前验货清单~~（pain-preshipment-check：雪姐判定为废话，已下架删除；DOA 防护改由 pain-dead-on-arrival 正文 + 验货条款覆盖）
- [x] 备件与售后：进口商如何建自己的备件池（已上线：pain-spare-parts-pool）

### D. 规格与适配
- [x] 电压/频率适配（全市场 220–240V 50Hz，少数需 110V）（已上线：pain-voltage-frequency）
- [x] 商用 vs 家用：耐久与保修怎么选（已上线：pain-commercial-vs-home）
- [x] 高海拔地区（哈萨克斯坦等）沸点影响与对策（已上线：pain-high-altitude）
- [x] 商用电磁炉功率怎么选（按餐厅类型）（已上线：pain-commercial-power）
- [x] 电磁炉 vs 电陶炉：选错炉型的终端退货风险 + 破除"必须换锅"误解（已上线：pain-induction-cookware-myth）
  - 素材（雪姐 2026-09-01 提供，写稿时提炼为采购决策钩子，**勿写成使用说明**）：①工作原理=电磁炉磁场直热锅具、玻璃面仅微温；电陶炉先热玻璃陶瓷面板再传锅、关火后余热持续。②体验=烧水 2–3 分钟 vs 5–6 分钟；电磁炉溢出液落低温玻璃可轻松擦、电陶炉高温使残渣焦结难清且易刮花、表面老化快。③清洁=电磁炉可铺纸巾吸油、电陶炉高温无法实现。④锅具=现代锅具多为通用设计，磁铁测锅底即可确认、无需全部更换。

### E. 使用与维护 — ⛔ 雪姐 2026-08-27：说明书/操作手册类不吸睛，一律不写，本组取消
- 错误代码 / 一直蜂鸣 排查（说明书类，不写）
- 多尘环境清洁与保养（说明书类，不写）

### F. ZCode 自拟痛点池（2026-09-05 雪姐授权自拟：利他思维、帮客户解决问题/创造价值；不写说明书、不写认证类）——按下列顺序每天自动取用一条

- [x] **样品很好、大货拉胯：工厂批量换料怎么防**（已上线：pain-bom-substitution）
  - 素材（ZCode 拟，写时提炼为采购防坑钩子）：①钩子=退货高峰总在开卖 2–3 个月后出现，根因常是工厂大货偷换料：铜线圈盘→铝盘、面板玻璃减薄、电源线/插头缩水、风扇降级。②客户 P&L：厂里省 1 美元，赔上的是你的退货率、差评和牌子。③给可抄进合同/PO 的 3 处条款：关键件品牌型号在 BOM 写死、封样（golden sample）双方签封、擅自换料=违约。④到货抽检 3 个快速对照点（整柜称重对 bill of loading、拆一台对照封样、关键件拍照留证）。走采购风控角度，勿写成验货说明书。
- [x] **便宜 2 美元的炉子为什么让你亏钱：保修成本总账**（已上线：pain-warranty-math）
  - 素材（ZCode 拟）：①钩子=故障率 1% 和 5% 的炉子进价只差几十美分，保修成本却差掉一个毛利点。②给算法：保修准备金 = 年销量 × 故障率 ×（换机成本 + 双程运费 + 处理工时）；便宜货真实成本 = 进价 + 运费 + 关税 + 保修金。③给比价表模板：按 TCO 比价而不是按单价比价，可直接抄进内部采购表。④利他落点：帮客户识破"低价陷阱"的算账工具。
- [x] **集装箱雨：海运霉变毁掉整柜炉子**（slug 建议：pain-container-rain）——⛔ 雪姐 2026-09-05 判定不要，取消
  - 素材（ZCode 拟）：①钩子=发东南亚的柜子开门一股霉味：海上昼夜温差让柜内结露滴水（container rain），纸箱软塌、彩盒霉斑、电路板受潮，零售端整批拒收。②向工厂要的防潮包装规格：真空/防潮袋、干燥剂用量与摆放、缠绕膜+柜顶防雨纸、瓦楞箱等级按潮湿市场加码。③装柜前 2 项自查（柜体干燥无破洞、垫木含水）。④可直接写进 PO 的一句话防潮条款模板。走物流风控角度，不是说明书。
- [x] **错过旺季=资金压一年：炉子采购日历**（已上线：pain-season-timing）
  - 素材（ZCode 拟）：①钩子=旺季前两周才下单，生产+海运要 60–90 天，到货已过季，资金和货架一起压一年。②主要市场旺季表：中亚/俄罗斯秋冬婚礼+新年前、印尼/马来斋月前零售高峰、非洲年末节日返乡季。③倒排公式：目标上架日 − 90 天（生产 30–45 + 海运 30–45 + 清点上架 7）= 最晚下单日。④利他落点：年度采购拆 2–3 批错峰下单，既赶旺季又不压库存。
- [x] **电网不稳的市场：发电机带得动商用炉吗**（已上线：pain-generator-power）
  - 素材（ZCode 拟）：①钩子=非洲/中亚不少餐馆靠发电机，电磁炉启动浪涌电流大，发电机容量不足就跳闸，客户以为是炉子坏了——退货+差评。②给选型口诀：发电机额定容量 ×0.8 反推可带炉子总功率；多台炉分时启动、商用大功率机型向工厂要软启动/浪涌参数。③开餐厅/投标前要向工厂问的 2 个参数。④对齐 pain-high-altitude / pain-commercial-power 的选型写法，勿写成操作手册。
- [x] **零下 30℃ 运输：俄罗斯/中亚冬季到货"死屏"**（已上线：pain-cold-climate）
  - 素材（ZCode 拟）：①钩子=冬季海运+陆运进中亚/俄罗斯，到货 LCD 发黑花屏、塑料件脆裂——低温超出电子件额定存储温度，不是质量问题却被当质量投诉。②询价时问工厂的 3 个低温规格：整机存储温度下限、LCD/电容低温等级、彩盒纸箱低温抗脆。③冬季收货流程：先 12–24 小时复温再通电验机，冷开机=批量"假故障"。④可写进采购条款的一句话。采购风险角度，非使用说明。
- [x] **柜子到了 30 台破损，找谁赔：FOB/CIF 货损责任**（slug 建议：pain-incoterms-damage）——⛔ 雪姐 2026-09-05 判定不要，取消
  - 素材（ZCode 拟）：①钩子=运输段货损，进口商找工厂、工厂指条款——风险划分看贸易术语，不懂就吃哑巴亏。②责任分界一句话讲清：FOB=装船后风险归买方；CIF=卖方负责投保但风险同样过船舷，谁投保谁向保险公司索赔；货运险档次覆盖差别。③给行动清单：哪段该买险、破损留证（照片+柜检记录）、向保险公司索赔的时效窗口。④贸易风控角度，不涉及认证/清关。
- [x] **"口头独家"一钱不值：区域独家经销怎么谈才有用**（slug 建议：pain-exclusivity）——⛔ 雪姐 2026-09-05 判定不要，取消
  - 素材（ZCode 拟）：①钩子=业务员口头答应"你独家"，半年后同款出现在隔壁进口商的货架，价格战打在自己地盘。②工厂愿意给独家的真实条件：首单量门槛、年采购量承诺、品牌/市场投入分摊。③合同必须写死 4 条：独家品类与型号清单、territory 边界、违约赔偿、期限与续约条件。④利他落点：独家是买来的护城河，不是聊出来的。
- [x] **帮你的零售客户算账：电磁炉 vs 液化气使用成本**（已上线：pain-induction-vs-lpg-cost）
- [x] **贴牌错印/混批：logo 印错、型号混装、标签错译怎么防**（已上线：pain-private-label-mixup）（ZCode 自拟，2026-09-17；OEM 品牌商最痛的整柜拒收风险，之前未覆盖）
- [x] **终端演示翻车丢单：零售/经销商现场演示失败怎么防**（已上线：pain-retail-demo-fail；雪姐 2026-09-28 已批，2026-09-30 发）
  - 素材（ZCode 拟，写时提炼为采购/销售风控钩子）：①钩子=样机发给下游零售商或经销商做端演示，结果开机不加热、面板误触、火力忽大忽小，现场翻车，单子直接黄。②根因常为：运输震动松脱、演示前没试机、电压/锅具不匹配（发 110V 市场却用 220V 样机）、操作界面语言不对。③利他落点：演示前做一次试机 + 匹配当地电压与锅具 + 切演示语言，把样机变成成交工具而非退货源头；用自然短句写，勿列"可抄进 PO 的 3 条"模板（09-22 铁律）。
- [x] ~~工厂倒闭/跑路致断供、模具丢失、旺季无货~~ → **已删除（2026-09-20）：教客户备备份供应商=伤害供应商利益，违反"利他不得伤供应商"新规**
  - 素材（ZCode 拟）：①钩子=非洲/东南亚液化气涨价换气难，终端用户算不清账就不换炉——进口商的货趴在仓库。②给进口商一套终端算账模板：代入当地电价/气价、热效率对比（电磁 ~85% vs 燃气 ~45%）、月燃料费对比公式，不写具体国家价格。③用法：印成零售小卡片或 WhatsApp 图，帮下游零售动销。④利他落点：你的货好卖，补货才会快。

（写作顺序=上面列表顺序，每日一篇；雪姐如觉得某条不该写，按老规矩标 [x] 注明取消即可，自动化会自动跳过。）

### G. 接手后新增待写池（2026-12-01 WorkBuddy 接手补入；沿用利他/防坑/算账口味，不写说明书、认证、物流责任、贸易条款、渠道谈判，不伤供应商）

- [x] ~~同一型号两批货面板色差：终端以为是假货或二手货~~（slug：pain-batch-color-drift）→ **已取消（2026-12-02）：雪姐判定"不写这些废话、未经审核不准发"，此类题材不写**
  - 素材：①钩子=补单时工厂换了面板供应商或批次，浅灰变深灰、LOGO 印刷深浅不一，同一个 SKU 摆在一起像两款货，零售商拒收、买家被投诉"混货"。②客户损失不是机器不能用，而是终端信任和退货率。③可做的动作：首单时把面板颜色、LOGO 印刷、外箱色卡随封样一起签封；补单前先寄一批小样对色，确认再排产。④落点=帮客户把"看起来不一样"这个隐形退货源堵在补单之前，不涉及认证、不涉及物流责任。
- [x] ~~试单到底订多少台：用试销数据反推首单，别拍脑袋~~（slug：pain-trial-order-size）→ **已取消（2026-12-03）：雪姐判定"这样的题材没意义"，此类题材不写**
  - 素材：①钩子=新市场第一次进货，订少了断货错过窗口，订多了压仓一年——两种都亏，而且亏法不一样。②算法：先小批量铺 3–5 个零售点，记 4 周周均动销，再按"目标上架日 − 生产 30–45 天 − 海运 30–45 天 − 上架 7 天"倒排，首单量 = 周均动销 × 覆盖周数，补货节奏按周动销而不是仓库满不满。③落点=给进口商一张能直接用的试单测算表，让首单变成可复算的决策，不是赌运气。
- [x] **半桥单炉 vs 半桥双炉的特点与好处**（已上线：article-half-bridge-single-vs-dual；2026-12-03 雪姐指定题材并审核通过发布，未走自动取用）
- [x] **按市场配货：四个区域该选哪款炉子卖得更快**（已上线：article-market-fit-stocking；2026-12-04 雪姐认可"站卖家一边、帮客户按市场选对货卖得更快"方向、审核通过发布，未走自动取用）
- [x] **零售包装如何让炉子在货架上自己卖起来**（已上线：article-retail-packaging-sell；2026-12-07 雪姐从待审草稿中批准发布，未走自动取用）
- [x] ~~SKU 铺太多反而是成本：多型号小批量的仓储与补货账~~（slug 建议：pain-sku-proliferation-cost）——⛔ **雪姐 2026-12-07 判定删除：算账/方法论类题材，12-03 已判没意义，草稿已删，不写。**
  - 素材：①钩子=为了让客户"选择多"，一次进 8 个型号各 100 台，结果每个型号都慢动销，仓储、盘点、备件、退换全跟着涨，畅销款反而缺货。②算账口径：把每个 SKU 的仓储占位、备件 SKU 数、最低起订量、周转天数摊进单台成本，低动销型号的"选择价值"常常抵不过持有成本。③落点=帮客户做减法：首单聚焦 2–3 个走量型号，把速度做起来再扩 SKU；不谈贸易条款、不谈货损责任。
- [x] ~~随货配件漏一样，整批货被终端退回~~（slug 建议：pain-missing-accessories）——⛔ **雪姐 2026-12-04 判定取消：利他不得伤商家自身利益。** 此题材标题即自曝"我家货缺件、会被退柜"，还教客户逐箱核对/索赔，等于教客户防我方、把退货与信誉风险揽到自家头上，违反铁律二，不写。
  - 素材（存档，勿用）：①钩子=机器没问题，但当地语言的操作卡、配套锅具、安装件少了一样，零售商没法直接上架卖，整批退回来——损失全在"最后 1%"的配套上。②根因是采购只核对主机型号，没把随货件清单当成交付项。③动作：首单前把"主机 + 随货件 + 本地语言资料"列成一张清单随封样确认，出货前按清单逐箱核对。④落点=帮客户把整柜货变成可直接上架的商品，不是教使用者怎么操作机器。
- [x] ~~"太吵了"退货：噪音期待没在下单前对齐~~（slug 建议：pain-noise-expectation）——⛔ **雪姐 2026-12-08 判定不要：草稿已删，不写。** 雪姐明确要回到半桥单双炉的技术文章，不写此类题材。
- [x] **半桥电路原理讲清楚：它是什么、为什么低火稳、为什么双炉与不稳电压市场靠它**（已上线：article-half-bridge-circuit-explained；2026-12-08 雪姐从待审草稿中批准发布，专讲电路原理本体，与已上线两篇半桥选型文角度互补）
- [x] **锅底放不下加热区：大炒锅/圆底锅市场的加热区与炉型匹配**（已上线：pain-pan-fit；2026-12-10 雪姐从两篇待审草稿中指定先发此篇，站卖家一边帮客户按锅具选对炉型，未走自动取用）
  - 素材：①钩子=东南亚/非洲/中亚家庭用 32–40 cm 炒锅、圆底 karahi，锅底大于加热圈时只有中间热、边缘夹生还晃锅，客户怪炉子，其实选型时没对锅底。②可做动作：量当地锅底直径与形状→要加热区直径与锅架规格→圆底走红外（兼容所有锅具）、平底走电磁→用当地锅在样品上试。③落点=帮客户把货选到"到货就能卖"，不是说明书。
- [x] **超薄便携电磁炉：哪些终端客户会复购、选货锁什么、补货节奏**（slug：article-portable-induction-range；2026-12-09 自拟出草稿，2026-12-16 经雪姐批准上线 ✅）
  - 素材（WorkBuddy 拟，站卖家一边、帮客户把生意做大）：①钩子=便携机是货架上周转最快的一条线，很多进口商却没进货。②可做的动作=先分清终端买家（租房客/学生/小户型/摊位/餐厅备用炉），再锁规格（功率档、单双灶、overheat/overvoltage/auto-shutoff/child lock 安全项、logo/包装/机身色/功能设定定制），再看补货节奏（标准 15–30 天、定制 30–45 天含打样）。③数据均来自产品档案，功率数值以报价为准不编造。④落点=帮客户补一条快周转产品线、把生意做大，不写退货/索赔/防厂。
  - 状态：✅ 已上线（2026-12-16，雪姐「今天发」批准）；commit 待填。草稿留档 `drafts/2026-12-09-article-portable-induction-range.md`。
- [x] **1 年保修怎么讲成终端下单的理由：listing 上那句话决定成交**（slug：article-warranty-trust；2026-12-10 自拟并出草稿）—— **已删除（2026-12-22 雪姐指令「其他4篇删除，不会发布」），草稿文件已删，未上线**
  - 素材（WorkBuddy 拟，站卖家一边、帮客户把货卖出去）：①钩子=终端在货架前犹豫"坏了没人管"，一句清楚的 1 年保修把犹豫变成下单，落点=成交而非退货。②可验证数据=1 年保修覆盖所有产品 + 四项标准安全保护（overheat/overvoltage/auto-shutoff/child lock），均来自产品档案。③可用动作=listing/报价/外箱同一行写清"保修期限 + 四项安全"，只承诺保修写明的内容，具体条款以报价单为准。④落点=把 Warranty 从成本项改写成促单话术，不写退货/索赔/防厂/认证/付款/FOB 到门价。
  - 状态：**已删除（2026-12-22）**。雪姐明确「其他4篇删除，不会发布」；草稿 `drafts/2026-12-10-article-warranty-trust.md` 已删除，从未上线、无线上页面需处理。
- [x] **触摸还是旋钮：控制面板按市场怎么选，才不会被终端当成故障**（slug：article-control-panel-market；2026-12-14 雪姐批准「明天直接发」，2026-12-15 已上线）
  - 素材（WorkBuddy 拟，站卖家一边、帮客户一次选对卖得动）：①钩子=进口商按自己喜好定触摸屏，终端湿手/油手/戴手套按不动，就把好炉子当故障，口碑与复购一起丢。②可比较差异=触摸适合干净家用厨房（平面好擦 + child lock），旋钮适合摊位/户外/戴手套（一转到位）。③可执行=先定控制方式→再定图标与丝印语言→与买家确认 child lock 位置→按定制周期倒排排产。④数据全来自产品档案（1800–5000W 覆盖家用与商用、功能设定/logo/包装/机身色可定制、定制 30–45 天含打样、MOQ 100）；价差与按键寿命无档案→不写数字、引导以报价为准。
  - 状态：**已上线（2026-12-15）**。雪姐 12-14 明确批准「control-panel-market 明天直接发」，按预授权执行、无需再问；正文 194 词 / Title 57 / Desc 148 / BLUF 37，站卖家一边、铁律二自检合规。线上 `article-control-panel-market.html` 200，sitemap/llms 已同步，IndexNow 与 GSC Inspection 已提交。
- [x] **嵌入式还是台式：按市场厨房的安装条件定机型形态**（slug：article-built-in-vs-countertop；2026-12-14 雪姐批准上线，已发布）
  - 素材（WorkBuddy 拟，站卖家一边、帮客户一次选对到货能卖）：①钩子=按外观和价格订了一柜嵌入式双灶，货到发现市场是旧台面、租房、摊位厨房，没人愿意开孔，货压仓而台式机照常走。②可执行=看新建/翻新占比→问谁负责开孔（橱柜商/石材店/买家自己）→看租房与搬家比例；嵌入式=双独立加热区+独立触控，台式/超薄=免开孔。③可锁定项=开孔尺寸与随箱开孔图、说明书语言、彩盒文案，均属 OEM 定制范围；MOQ 100/型号起、打样 7–10 天；量产交期以报价单为准。
  - 状态：**已上线（2026-12-14）**。雪姐明确批准发布；正文 191 词 / Title 54 / Desc 154 / BLUF 35，站卖家一边、铁律二自检合规；线上 `article-built-in-vs-countertop.html` 200，sitemap/llms 已同步，IndexNow 与 GSC Inspection 已提交。
- [x] **只进一个价位最慢：用功率/灶数/形态搭入门—中端—高端三档阶梯组货**（slug：article-price-tiers；2026-12-14 自拟并出草稿）—— **已删除（2026-12-22 雪姐指令「其他4篇删除，不会发布」），草稿文件已删，未上线**
  - 素材（WorkBuddy 拟，站卖家一边、帮客户一次进对货结构、覆盖更多买家、把生意做大）：①钩子=只进单一价位，预算型买家嫌贵走低端、要双灶/商用功率的走高端，货卡在竞争最狠的中间价、整柜走得慢。②可执行=用现成机型搭梯子——入门单灶 1800W 起 / MOQ 100 走量，中端双灶或更高功率做利润核心，高端半桥双灶/商用机/红外电陶炉（兼容所有锅具）；三档都是真实产品线。③可比较差异与动作=用灶数/功率段/机身色/包装拉开，均属 OEM 定制（logo/包装/机身色/功率规格/功能设定），让每档看起来是刻意设计；MOQ 与交期以报价单为准。
  - 状态：**已删除（2026-12-22）**。雪姐明确「其他4篇删除，不会发布」；草稿 `drafts/2026-12-14-article-price-tiers.md` 已删除，从未上线、无线上页面需处理。

### H. 关键词反哺新增（2026-12-14 周一关键词分析周报产出；全部 [ ] 待雪姐批，不自动写发）
> 数据来源：GSC Search Analytics 最近 7 个完整日（2026-12-06~12-12）。实测仅 5 个词有展示、合计 8 次、0 点击，全部为 induction vs infrared 对比词族，全部落在 `article-induction-vs-infrared.html`，平均排名 65–88（远离 8–20 临界区）。数据量极小，结论只覆盖实际展示到的词；谷歌省略低量与匿名查询，不代表无其他需求。两篇均站卖家一边、促单导向，不写退货/索赔/防厂/认证/说明书/付款/FOB 到门价；参数以报价单为准不编造。

- [x] **把"电磁 vs 电陶"变成货架前 30 秒成交话术：给零售商的一页对比**（slug：article-induction-vs-infrared-sell-sheet；2026-12-17 经雪姐批准上线 ✅）
  - 对应词：`induction cooker vs infrared` / `what is the difference between induction cooktop and infrared cooktop`（问句式，买家处在早期了解阶段）
  - 动作：新增内容页，给进口商一张能直接转给下游销售的回答模板——什么终端客户推电磁（要快、好清洁）、什么客户推电陶（圆底锅/老锅、不挑锅具），把高频对比疑问变成终端当场能选的理由→促成交。自然短句，不列 PO 模板。
  - 状态：✅ 已上线（2026-12-17，雪姐「明天发」预授权批准）。草稿留档 `drafts/2026-12-15-article-induction-vs-infrared-sell-sheet.md`。
- [x] **电磁+电陶两条线一起进：只押一种炉型会少覆盖一半终端**（slug 建议：article-dual-line-stocking）—— **已删除（2026-12-22 雪姐指令「其他4篇删除，不会发布」），草稿文件已删，未上线**
  - 对应词：`infrared cooker vs induction cooker` / `induction vs infrared cooktop`（对比词族延伸的选货意图）
  - 动作：新增内容页，讲清两种炉型终端客群互补——电磁主打快热/易清洁的城市家庭，电陶兼容所有锅具、适合圆底锅/老锅市场；进口商两条线一起进，一次覆盖更多终端买家→多下单。与已上线 article-market-fit-stocking（按区域选款）、待批 article-price-tiers（价位阶梯）维度不同，不撞车。
  - 状态：**已删除（2026-12-22）**。雪姐明确「其他4篇删除，不会发布」；草稿 `drafts/2026-12-16-article-dual-line-stocking.md` 已删除，从未上线、无线上页面需处理。
- [x] **工厂直采还是经贸易商下单：进口商怎么选供应商才把货做对、把生意做大**（slug：article-factory-direct-vs-trader；2026-12-17 自拟并出草稿）—— **已删除（2026-12-22 雪姐指令「其他4篇删除，不会发布」），草稿文件已删，未上线**
  - 素材（WorkBuddy 拟，站卖家一边、Vortix 本身是佛山源头工厂）：①钩子=中间商多一层，定制/规格/售后责任易失真，出事工厂与贸易商互相推诿，砸的是进口商自己的货架与招牌。②可验证数据=logo/packaging/body colour/power/function settings 可定制、MOQ 100、1 年保修、四项标准安全保护、佛山顺德源头工厂 since 2010 / 100+ 品牌（均来自产品档案）。③可执行=下单前书面确认定制范围/保修条款/标准与定制交期口径（交期以报价单为准）+ 视频看厂 + 指定单一对接人。④落点=帮客户选对供应商、把货做对、长期合作多下单，促单导向，不写退货/索赔/防厂/砍价/认证/付款/FOB 到门价。
  - 状态：**已删除（2026-12-22）**。雪姐明确「其他4篇删除，不会发布」；草稿 `drafts/2026-12-17-article-factory-direct-vs-trader.md` 已删除，从未上线、无线上页面需处理。
- [x] **红外陶瓷炉怎么发热、为什么不挑锅、哪些终端客群会复购、下单锁什么**（已上线：article-infrared-cooker-technology；2026-12-18 雪姐明确批准「可以发布」，硬技术选货角度）
  - 对应空白：已上线 article-induction-vs-infrared（选哪个对比）、article-induction-vs-infrared-sell-sheet（零售商 30 秒话术）、（原立项的 article-dual-line-stocking 两条线组货已于 2026-12-22 删除）都只给"红外兼容所有锅具"这个结论，无一篇讲红外炉本体发热原理 + 复购客群 + 选货锁定项。
  - 素材（WorkBuddy 拟，站卖家一边、Vortix 同时供电磁与电陶两条线）：①发热原理=陶瓷玻璃面板下电热元件加热玻璃→辐射进锅底，无磁场、无需线圈匹配，故兼容所有锅具（圆底炒锅/老锅/玻璃/陶锅）。②复购客群=用圆底 karahi/炒锅的市场、保留老锅的家庭，不换锅就能用，吃到电磁炉覆盖不到的厨房；与电磁线并排进，一柜覆盖两类厨房→卖得更快多返单。③下单可锁=功率档/控制方式/机身色/logo/包装可定制、MOQ 100、1 年保修、四项安全保护；红外单炉功率档案未列，不写瓦数、引导以报价单确认。④落点=帮客户多覆盖一类终端、把生意做大，促单导向，不写退货/索赔/防厂/算账/认证/付款/FOB 到门价。
  - 状态：**已上线（2026-12-18）**。雪姐明确批准「可以发布」。草稿留档 `drafts/2026-12-18-article-infrared-cooker-technology.md`；正文 165 词 / Title 52 / Desc 144 / BLUF 42，站卖家一边、铁律二自检合规。线上 `article-infrared-cooker-technology.html` 200，sitemap 48 条、llms 含导读+问法；commit 见工作记录，IndexNow 与 GSC Inspection 已提交。
- [x] **电磁感应加热原理：电怎么变成热、为什么锅热而玻璃不热、终端三问怎么答**（已上线：article-induction-heating-principle；2026-12-19 雪姐明确批准「发布」，硬技术选货角度，与红外篇成姊妹篇）
  - 对应空白：已上线 half-bridge-circuit-explained 讲电路拓扑（IGBT+LC 谐振+频率调功）、cookware-magnetism 讲什么锅能用、pain-induction-vs-lpg-cost 讲成本账、pain-radiation-fear 只引用一句"heats the pan, not the air"——**无一篇系统讲电磁感应发热的物理原理本体**。与昨日上线 infrared-cooker-technology 成姊妹篇（一讲电磁发热、一讲红外发热），原理/炉型不同不撞车。
  - 素材（WorkBuddy 拟，站卖家一边、Vortix 同时供电磁与电陶两条线）：①原理=高频交流电→线圈→交变磁场→磁性锅底涡流→锅自身发热，玻璃只承载不发热。②促单=三条可讲事实（快且响应好/面板凉好擦/效率~85% vs 燃气~45%）+ 两个高频疑问（玻璃为什么凉/为什么要磁性锅）自答。③下单可锁=功率档/控制方式/安全项/logo/包装可定制、全系列 1800–5000W、向工厂要线圈与效率规格、引导以报价单为准。④FAQ 第2问用"非磁性锅客户→我方红外炉兼容所有锅具"把话题引到自家另一条线。⑤落点=帮客户货架前当场成交、多返单，促单导向，不写退货/索赔/防厂/算账/认证/付款/FOB 到门价/噪音。
  - 状态：✅ **已上线（2026-12-19）**。雪姐明确批准「发布」。草稿留档 `drafts/2026-12-19-article-induction-heating-principle.md`；正文 178 词 / Title 57 / Desc 147 / BLUF 39，站卖家一边、铁律二自检合规。线上 `article-induction-heating-principle.html` 200，sitemap 48 条（删 wrong-plug -1 + 本篇 +1）、llms 含导读+问法；封面 page7_img1.jpeg。commit 见工作记录，IndexNow 与 GSC Inspection 已提交。
- [x] **电磁 + 电陶两条线统一贴牌：把两种炉型做成一套 OEM 货架系列**（已上线：article-oem-dual-line-branding；2026-12-23 雪姐明确批准「发布」）
  - 对应词（沿用 2026-12-14 实测，非本周新数据）：`induction cooker vs infrared cooker` / `induction vs infrared cooktop`（对比词后半段「选完炉型怎么下单」意图）
  - 动作：新增内容页 + 从 `article-induction-vs-infrared.html`、`article-induction-vs-infrared-sell-sheet.html`、待批 `article-dual-line-stocking` 补内链。站卖家一边：Vortix 同时供电磁与电陶两条线，logo / 机身色 / 彩盒 / 功能设定均可 OEM 定制，进口商可把两类终端厨房做成统一视觉的一套货架系列，提升货架辨识度与返单。与待批 `article-dual-line-stocking`（为什么两条线都要进）、已上线 `article-retail-packaging-sell`（单品包装）、`pain-oem-brand`（单一品牌启动）角度不撞车。
  - 合规自检：促单导向，不写退货/索赔/防厂/砍价/认证/说明书/付款/FOB 到门价/PO 模板；MOQ 100、1 年保修、四项安全保护均取自产品档案，价差与交期以报价单为准。
  - 状态：**✅ 已上线（2026-12-23）**。雪姐明确批准「发布」；草稿留档 `drafts/2026-12-23-article-oem-dual-line-branding.md`；正文 195 词 / Title 55 / Desc 153 / BLUF 44，站卖家一边、铁律二自检合规。线上 `article-oem-dual-line-branding.html` 200，sitemap 50 条、llms 含导读+问法。
- [x] **电磁炉怎么知道锅温、怎么把小火稳住：面板下测温探头与反馈闭环原理，终端三问怎么答**（已上线：article-temperature-control-sensor；2026-12-22 雪姐明确批准「发布」，第三块硬技术角度）
  - 对应空白：已上线 infrared-cooker-technology（红外发热原理）、induction-heating-principle（电磁感应发热原理，讲"热从哪来"）、half-bridge-circuit-explained（讲"功率怎么调"，仅顺带提 linear power control→low steady heat）——**无一篇系统讲"温度怎么测、怎么反馈稳住小火"**。三块互补：发热原理 / 功率调节 / 测温闭环，不撞车。
  - 素材（WorkBuddy 拟，站卖家一边）：①原理=面板下测温探头读取锅底回传温度→反馈给控制板→平滑调功；对比通断脉冲式（全开/全关致锅温忽高忽低），闭环能稳住小火炖煮/保温。②市场落点=中亚/俄罗斯买家最吃"稳火炖煮"（粥/酱汁/保温），帮客户在货架前把"低火稳、粥不糊"讲清楚→终端信服→促单多返单。③下单可锁=向工厂要 sensor layout 与 simmer test 数据，引导以规格书为准；产品档案无 NTC 探头型号/温度点具体数值，正文不写任何具体参数。④合规=促单导向，不写退货/索赔/防厂/算账/认证/付款/FOB 到门价/噪音；铁律二自检不把问题揽到自家头上。
  - 状态：**✅ 已上线（2026-12-22）**。雪姐明确批准「发布」；草稿留档 `drafts/2026-12-22-article-temperature-control-sensor.md`；正文 199 词 / Title 57 / Desc 150 / BLUF 48，站卖家一边、铁律二自检合规。封面 scene_kettle_breakfast.jpg（烧水壶保温场景）；线上 article-temperature-control-sensor.html 200，sitemap 49 条、llms 含导读+问法；commit 见工作记录，IndexNow 与 GSC Inspection 已提交。

- [~] **红外电陶炉怎么控温：加热盘的热惯性与稳火慢炖，终端三问怎么答**（草稿已出待审：article-infrared-temperature-control；2026-12-24 手动补池并出稿，防 20:00 自动任务重复）
  - 对应空白：已上线 `article-infrared-cooker-technology` 讲"热从哪来"（电热元件加热陶瓷玻璃→辐射进锅底）、`article-temperature-control-sensor` 讲电磁炉"温度怎么测、怎么反馈稳住小火"——**无一篇讲红外电陶炉自己的温控方式与热惯性**。三块互补：红外发热原理 / 电磁测温闭环 / 红外温控与适用场景，不撞车。
  - 素材（WorkBuddy 拟，站卖家一边、Vortix 同时供电磁与电陶两条线）：①原理=红外炉的加热盘热惯性较大，靠温度反馈调节加热功率、而不是频繁大幅通断，温度变化更平缓；不编具体探头型号/温度点/功率数值，产品档案无则引导以规格书为准。②市场落点=中亚/俄罗斯/东南亚/非洲的慢炖、煲汤、保温、砂锅/陶锅/圆底锅场景，热惯性让红外炉"升温稍慢但稳、不挑锅"，帮客户把红外的稳火慢炖讲成终端下单理由→多返单。③下单可锁=向工厂要温控方式、加热盘规格、慢炖/保温测试资料，功率/控制方式/机身色/logo/包装可定制范围以报价单为准。④合规=促单导向，不写退货/索赔/防厂/算账/认证/付款/FOB 到门价/噪音；铁律二自检不把问题揽到自家头上。
  - 状态：**[~] 草稿已出待审（2026-12-24 19:5x 手动产出）**，文件 `drafts/2026-12-24-article-infrared-temperature-control.md`；Title58/Desc140/BLUF34/正文192词全过，站卖家一边、铁律二自检合规。**未上线，须雪姐明确批准才发布**；20:00 自动任务应跳过（无 [ ] 项）。

- [x] **半桥电磁炉采购总览：half bridge 在货架上意味着什么、按市场配哪些机型、下单锁什么**（已上线：article-half-bridge-induction-cooker；2026-12-24 雪姐「先发第1个」明确批准）
  - 对应词：`half bridge`（近90天曝光 26，全站第一大词）/ `half bridge induction cooker` / `half bridge induction heating appliance`（3）。填补主词落地页偏电路原理、缺采购视角总览的空白，并把已上线三篇半桥文内链成簇。
  - 角度区隔：已上线 `article-half-bridge-single-vs-dual`（单双炉选型）、`article-half-bridge-circuit-explained`（电路拓扑本体）、`article-half-bridge-dual`（双炉满功率论证）；本篇专讲采购总览与货结构决策，不重复。
  - 合规：站卖家一边（帮客户一次进对货→终端成交→多返单）；不写退货/索赔/防厂/算账/认证/付款/FOB 到门价/噪音；参数均出自产品档案，交期不写数字。
  - 状态：**✅ 已上线（2026-12-24）**。雪姐明确批准「先发第1个」；草稿留档 `drafts/2026-12-24-article-half-bridge-induction-cooker.md`；Title58 / Desc133 / BLUF41 / 正文192词全过，站卖家一边、铁律二自检合规。线上 `article-half-bridge-induction-cooker.html` 200，sitemap 51 条、llms 含导读+问法。
- [x] **不稳电压市场的半桥电磁炉：低反向电压应力与柔和开关带来的选货理由、下单锁哪些测试**（已上线：article-half-bridge-voltage-swings；2026-12-25 雪姐明确批准「发这个」）
  - 对应词：`half bridge` 词族 + 中亚/俄罗斯/非洲不稳电压与发电机供电选货意图；`llms.txt` 已载半桥耐电压波动原理但无专文落地。
  - 角度区隔：已上线 `article-half-bridge-circuit-explained`（电路拓扑是什么）、`pain-voltage-spike`（尖峰防护）、`pain-generator-power`（发电机容量匹配）；本篇只讲半桥拓扑对电网波动的适应性及采购锁定项（低火测试/双炉满载测试/四项保护）。
  - 合规：站卖家一边；不写退货/索赔/防厂/算账/认证/付款/FOB 到门价；不写具体电压上下限，引导以 model spec / quote 为准。
  - 状态：**✅ 已上线（2026-12-25）**。雪姐明确批准「发这个」；草稿留档 `drafts/2026-12-24-article-half-bridge-voltage-swings.md`；Title56 / Desc147 / BLUF34 / 正文196词全过，站卖家一边、铁律二自检合规。线上 `article-half-bridge-voltage-swings.html` 200，sitemap 52 条、llms 含导读+问法。

- [~] **半桥电磁炉终端 30 秒话术：把技术规格翻成经销商可照读的三句成交理由**（草稿已出待审：article-half-bridge-dealer-pitch；2026-12-25 补池，延续雪姐「half-bridge 写关于这类的文章，增加曝光」方向）
  - 对应词：`half bridge`（近90天曝光 26，全站第一大词）。填补"半桥技术文/采购总览都有、缺经销商柜台话术"的空白，与已上线 `article-induction-vs-infrared-sell-sheet`（炉型对比话术）主题不同。
  - 角度区隔：已上线 `article-half-bridge-induction-cooker`（采购总览）、`article-half-bridge-circuit-explained`（电路原理）、`article-half-bridge-single-vs-dual`（单双炉选型）、`article-half-bridge-dual`（双炉满功率）、待审 `article-half-bridge-voltage-swings`（不稳电压选货）；本篇只给经销商逐字可念的三句话 + 柜台卡/WhatsApp 目录落地。
  - 合规：站卖家一边（帮客户把半桥卖点讲到终端成交→多返单）；不写退货/索赔/防厂/算账/认证/付款/FOB 到门价/噪音；不编参数，以 model spec / quote 为准。
  - 状态：**[~] 草稿已出待审（2026-12-25 19:1x）**，文件 `drafts/2026-12-25-article-half-bridge-dealer-pitch.md`；Title56 / Desc153 / BLUF38 / 正文183词全过。**未上线，须雪姐明确批准才发布**。

- [x] **IGBT 半桥：两只 IGBT 怎么分担负载与电压应力，下单该确认哪些器件规格**（已上线：article-igbt-half-bridge；2026-12-26 雪姐明确批准「发这个」）
  - 对应词：`igbt half bridge`（累计曝光 2，精确词落地页）/ `half bridge` 31 / `half bridge circuit` 5 / `half-bridge` 2，半桥词族合计 43。
  - 角度区隔：已上线 `article-half-bridge-circuit-explained`（整体拓扑：两只 IGBT + LC 谐振 + 频率调功）、`article-half-bridge-voltage-swings`（不稳电压市场选货与测试锁定）、`article-half-bridge-induction-cooker`（采购总览）、`pain-igbt-overheat`（IGBT 过热与风扇散热配置）；本篇专讲两只 IGBT 交替导通与电压应力这一器件层面，不重复测试方法或风扇配置。
  - 合规：站卖家一边（帮客户读懂规格书、把器件余量讲成耐用卖点→多返单）；不写退货/索赔/防厂/算账/认证/付款/FOB 到门价/噪音；不编 IGBT 型号与电压电流等级，引导以 model spec / quote 为准。
  - 状态：**✅ 已上线（2026-12-26）**。雪姐明确批准「发这个」；草稿留档 `drafts/2026-12-26-article-igbt-half-bridge.md`；Title49 / Desc152 / BLUF37 / 正文181词全过，站卖家一边、铁律二自检合规。线上 `article-igbt-half-bridge.html` 200，sitemap 53 条、llms 含导读+问法。

## 2026-12-26 数据驱动补池（雪姐「看哪些有曝光和点击，围绕它多写」指令；按 GSC 全周期实测词群）
- [x] **半桥输出是什么：高频交流输出与频率调功为什么让低火更稳**（已上线：`article-half-bridge-output`；2026-12-29 雪姐明确批准「发」）
  - 对应词：`what is half circuit` 2（排名9）、`what is a half bridge` 1（排名11）、`what is a half bridge output` 1（排名11）、`what is half bride` 1（排名11）——**排名 9–11，全站离首页最近的曝光词群**。
  - 角度区隔：与电路组成、IGBT 器件分工、双炉满功率、采购总览、不稳电压均不同，本篇专讲「输出」这一可测量层。
  - 状态：**✅ 已上线（2026-12-29）**。雪姐明确批准「发」；草稿留档 `drafts/2026-12-26-article-half-bridge-output.md`；Title50 / Desc143 / BLUF33 / 正文181词全过，站卖家一边、铁律二自检合规。
- [~] **单端 vs 半桥电路：入门档与主力档怎么配货、升级理由怎么讲**（草稿已出待审：`article-single-ended-vs-half-bridge`；2026-12-26 补池）
  - 对应词：`single ended vs half bridge induction heating circuit` 1（排名30，高意图对比词）。
  - 角度区隔：与单双炉选型、半桥电路本身、IGBT 分工均不同，本篇做两种拓扑的货盘阶梯对比，单端与半桥均正面表述、不自贬入门线。
  - 状态：**[~] 草稿已出待审（2026-12-26 09:5x）**，文件 `drafts/2026-12-26-article-single-ended-vs-half-bridge.md`；Title60 / Desc142 / BLUF40 / 正文183词全过；**未上线，须雪姐明确批准才发布**。
- [~] **电磁 vs 电陶哪个更好：锅具/菜式/电网三问判定框架**（草稿已出待审：`article-induction-vs-infrared-which-is-better`；2026-12-26 补池）
  - 对应词：`induction cooker vs infrared cooker which is better` 1（排名57）、`infrared cooker vs induction cooker which is better` 1（排名54）、`induction cooker vs infrared` 1（排名69）、`difference between induction and infrared cooker` 1（排名52）、`what is the difference between induction cooktop and infrared cooktop` 1（排名74）——词族合计约 57 曝光但主词排名 53.4，用长尾专篇做内链簇推主词。
  - 角度区隔：`article-induction-vs-infrared` 讲进口商按市场配货、`article-induction-vs-infrared-sell-sheet` 给零售商柜台话术；本篇专答 `which is better` 的三问判定。
  - 状态：**[~] 草稿已出待审（2026-12-26 09:5x）**，文件 `drafts/2026-12-26-article-induction-vs-infrared-which-is-better.md`；Title56 / Desc145 / BLUF44 / 正文147词全过；**未上线，须雪姐明确批准才发布**。

## 2026-12-28 周度关键词反哺补池（GSC 12-21~12-27 实测；仅本地待写池，未写未发）
- [~] **品牌词与采购信任承接：中亚/俄罗斯/东南亚/非洲进口商为什么选 Vortix，从选型号到返单怎么配合**（草稿已出待审：`article-why-choose-vortix`；2026-12-29 20:00 自动任务产出，防重复出稿）
  - 对应词：`vortix` 1（排名 50.0）/ `vortix home` 2（排名 51.5），均落首页、0 点击；本周 26 词 / 60 展示 / 0 点击，主矛盾是「搜到但不点、点了不询盘」，需要一个把品牌信任与合作路径讲清的决策页，集中承接品牌词与 WhatsApp/邮件入口。
  - 角度区隔：与首页全产品线总览不同；与 `pain-oem-vs-odm`（OEM/ODM 定义区别）、`pain-production-scheduling`（排产节点）、`article-market-fit-stocking`（按区域配货）均不撞车。本篇只讲「我方怎么配合客户把一单做成并持续返单」——选型号与打样试锅、统一贴牌与本地语言包装、1 年保修与四项标准保护、MOQ 100 起与一柜混装，具体交期与报价以报价单为准。
  - 合规：站卖家一边、促成单与长期合作；不写认证/清关、说明书/参数表、付款条款、CIF/DDP 到门价、PO 模板清单，不自曝缺件/色差/断供，不教客户防厂或索赔。数字只用产品资料原文（MOQ 100 / 1 年保修 / 1800W–5000W / 四项标准保护），其余引导 WhatsApp 私聊。英文、≤200 词。
  - 状态：**[ ] 未勾选、本地待写池**，供每日草稿任务取用；须雪姐明确批准草稿后才可上线。本周期未写草稿、未发布、未推送。

## 2026-12-28 首页边缘长尾词补池（雪姐「找出客户点击的长尾词来展开写 blog」指令）
> 查实 GSC 全周期 41 个查询词均无点击归因（全站唯一 1 次点击来自 usa 的 `pain-insect-proof.html`、无词归因），故按「排名 8.5–11.5 位、最接近被点击的长尾词」优先落地；排名 ≤11.5 的词簇中仅 `induction heating temperature control` 尚无专页，另补 `half bridge induction heating appliance`（23 位、3 曝光）。

- [x] **电磁炉整机控温设定：功率分段、慢炖/保温档与市场适配**（已上线：`article-induction-heating-temperature-control`；2026-12-28 雪姐明确批准「发」）
  - 对应词：`induction heating temperature control`（2 曝光、**排名 9.0**，0 点击，全站首页边缘词中唯一无专页者）。
  - 角度区隔：`article-temperature-control-sensor` 讲传感器测温与反馈闭环原理；本篇讲整机功率分段、预设档位与市场适配，可与传感器文内链成簇。
  - 状态：**✅ 已上线（2026-12-28）**。雪姐明确批准「发」；草稿留档 `drafts/2026-12-28-article-induction-heating-temperature-control.md`；Title50 / Desc140 / BLUF36 / 正文172词全过，站卖家一边、铁律二自检合规。
- [~] **半桥电磁炉整机形态与渠道匹配：台式/嵌入式/轻商用怎么配**（草稿已出待审：`article-half-bridge-induction-appliance`；2026-12-28 补池）
  - 对应词：`half bridge induction heating appliance`（3 曝光、排名 23.0，半桥词族曝光第 3 高，尚无精确词落地页）。
  - 角度区隔：与单双炉选型、台式嵌入式市场适配、半桥采购总览均不同，本篇专讲半桥整机形态与销售渠道匹配。
  - 状态：**[~] 草稿已出待审（2026-12-28 21:5x）**，文件 `drafts/2026-12-28-article-half-bridge-induction-appliance.md`；Title55 / Desc148 / BLUF36 / 正文181词全过；**未上线，须雪姐明确批准才发布**。

## 写作计划（6 周，每周一自动化上线；之后循环补充 A–E 剩余项）
- **W1** ✅ pain-oem-brand（已上线）；pain-nigeria-soncap 已删除（2026-08-27 雪姐判定废话）
- **W2** ✅ 电压/频率适配 (pain-voltage-frequency，含 FAQ 结构化数据) — 已上线；pain-kenya-pvoc 已删除（2026-08-27 雪姐判定废话）
- **W3** ✅ 如何安全付款 (pain-safe-payment) + 出货前验货清单（均已下架删除）
- **W3 增补（2026-08-26）** ✅ 可靠性新增 2 篇：pain-cooling-fans（2/4 风扇可按市场定制散热）+ pain-insect-proof（防虫/防蟑螂密封结构）
- **W4**：商用 vs 家用 + 集装箱装载量计算
- **W5**：✅ pain-kazakhstan-eac + ✅ pain-spare-parts-pool（备件与售后）
- **W6**：✅ 高海拔对策（哈萨克斯坦等，非说明书式、属采购选型痛点）（已上线：pain-high-altitude）

## 增强被推荐概率（GEO 优化，按周叠加）
1. 每篇加 **FAQ 结构化数据**（抢 Google "People also ask" + ChatGPT 引用）—— W2 起叠加。
2. 内链成簇（related 字段已做，保持每篇 3 条相关链接）。
3. 用 **GSC** 看哪些 query 带来曝光，缺什么补什么（数据驱动扩内容）。
4. llms.txt 随文章增加同步更新（已含 Blog 段）。
