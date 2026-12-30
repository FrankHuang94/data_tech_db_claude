"""Original SVG diagrams for the executive overview. Labels are Chinese; exec_overview_en.py supplies the English ones."""
from __future__ import annotations

from zh_exec_overview_charts import BLUE, GREEN, GREY, GRID, INK, MUTED, ORANGE, VERM, svg, t

NAVY = "#0b3c66"
PALE, WARM = "#eaf2f8", "#fff0e0"


def box(x, y, w, h, title, sub="", fill=PALE, stroke=BLUE, size=11, sub_size=9.2) -> str:
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1" rx="3"/>'
    subs = [s for s in sub.split("\n") if s]
    total = size + len(subs) * (sub_size + 3)
    y0 = y + (h - total) / 2 + size - 1
    out += t(x + w / 2, y0, title, size, "middle", NAVY, 700)
    for i, s in enumerate(subs):
        out += t(x + w / 2, y0 + (i + 1) * (sub_size + 3), s, sub_size, "middle", INK)
    return out


def arrow(x1, y1, x2, y2, color=MUTED, dash=False) -> str:
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 6 * math.cos(a), y2 - 6 * math.sin(a)
    p = [(x2, y2), (hx - 3.6 * math.sin(a), hy + 3.6 * math.cos(a)), (hx + 3.6 * math.sin(a), hy - 3.6 * math.cos(a))]
    d = ' stroke-dasharray="4 3"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{color}" stroke-width="1.3"{d}/>'
            f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="{color}"/>')


def dia(w, h, body, label) -> str:
    return svg(w, h, body, label).replace('class="chart"', 'class="dia"')


def btree_lsm() -> str:
    o = [t(165, 13, "B 树：就地更新，读得快", 12, "middle", NAVY, 700), t(525, 13, "LSM 树：先追加、后合并，写得快", 12, "middle", NAVY, 700)]
    o.append(box(125, 24, 80, 24, "根页"))
    for i, x in enumerate((30, 130, 230)):
        o.append(arrow(165, 48, x + 35, 66) + box(x, 66, 70, 24, "中间页"))
        for j in (0, 1):
            hot = i == 1 and j == 1
            o.append(arrow(x + 35, 90, x + 14 + j * 42, 106) + box(x - 5 + j * 42, 106, 38, 24, "叶页", fill=WARM if hot else PALE, stroke=VERM if hot else BLUE, size=9.5))
    o.append(t(165, 146, "一次写入 = 找到那一页并改写（橙色）", 10, "middle", MUTED))
    o.append(box(400, 24, 110, 26, "内存表", fill=WARM, stroke=VERM) + t(392, 41, "写入", 10, "end", INK) + arrow(394, 37, 400, 37))
    o.append(arrow(455, 50, 455, 64) + t(462, 61, "写满后整体落盘", 9.5, color=MUTED))
    for i in range(4):
        o.append(f'<rect x="{400 + i * 34}" y="66" width="30" height="15" fill="{PALE}" stroke="{BLUE}"/>')
    o.append(t(545, 78, "第 0 层：新的有序文件", 9.5, color=INK) + arrow(455, 82, 455, 95) + t(462, 92, "后台压缩合并", 9.5, color=MUTED))
    for i in range(3):
        o.append(f'<rect x="{400 + i * 46}" y="97" width="42" height="15" fill="{PALE}" stroke="{BLUE}"/>')
    o.append(t(545, 109, "第 1 层：更大、更有序", 9.5, color=INK))
    o.append(f'<rect x="400" y="117" width="134" height="15" fill="{PALE}" stroke="{BLUE}"/>' + t(545, 129, "第 N 层：绝大多数数据", 9.5, color=INK))
    o.append(t(525, 146, "读取可能要查多层，靠布隆过滤器与缓存补救", 10, "middle", MUTED))
    return dia(700, 152, "".join(o), "B 树与 LSM 树结构对比")


def row_col() -> str:
    cols, colr = ["订单号", "客户", "地区", "金额"], [BLUE, GREY, GREEN, VERM]
    o = [t(0, 12, "行式：一行的所有字段挨着放（适合 OLTP）", 11, weight=700, color=NAVY), t(0, 72, "列式：一列的所有值挨着放（适合 OLAP）", 11, weight=700, color=NAVY)]
    w = 42
    for r in range(4):
        for c in range(4):
            x = (r * 4 + c) * (w + 1) + r * 4
            o.append(f'<rect x="{x}" y="20" width="{w}" height="20" fill="{colr[c]}" opacity="{1 if c == 3 else .32}"/>' + t(x + w / 2, 34, cols[c], 9.5, "middle", "#fff" if c == 3 else INK))
            x2 = (c * 4 + r) * (w + 1) + c * 4
            o.append(f'<rect x="{x2}" y="80" width="{w}" height="20" fill="{colr[c]}" opacity="{1 if c == 3 else .32}"/>' + t(x2 + w / 2, 94, cols[c], 9.5, "middle", "#fff" if c == 3 else INK))
    o.append(t(0, 54, "查询“总金额”：要跳着读，每行都被拖进来", 10, color=MUTED) + t(0, 114, "查询“总金额”：只读最后一段连续数据，而且同类值压缩率高", 10, color=MUTED))
    return dia(700, 118, "".join(o), "行式与列式存储布局对比")


def decouple() -> str:
    o = [t(160, 13, "老一代：无共享 MPP（Teradata、早期 Redshift）", 11, "middle", NAVY, 700), t(520, 13, "云数仓：存算分离（Snowflake 2016 论文）", 11, "middle", NAVY, 700)]
    for i in range(3):
        x = 15 + i * 100
        o.append(box(x, 28, 88, 30, f"计算节点 {i + 1}") + box(x, 60, 88, 30, f"数据分片 {i + 1}", fill="#f1f3f5", stroke=GREY))
    o.append(t(160, 108, "数据焊在节点上：扩容要重新分布数据，", 10, "middle", MUTED) + t(160, 121, "算力和容量只能一起买", 10, "middle", MUTED))
    o.append(box(380, 24, 280, 22, "云服务层：元数据、优化器、权限", fill="#e7efe9", stroke=GREEN, size=10.5))
    for i, n in enumerate(("BI 仓库", "ETL 仓库", "AI 仓库")):
        o.append(box(380 + i * 96, 54, 88, 26, n, size=10.5) + arrow(424 + i * 96, 92, 424 + i * 96, 81))
    o.append(box(380, 92, 280, 22, "共享对象存储：唯一一份持久数据", fill=WARM, stroke=VERM, size=10.5))
    o.append(t(520, 128, "各团队按需开关自己的计算集群，互不排队，按秒付费", 10, "middle", MUTED))
    return dia(700, 134, "".join(o), "无共享架构与存算分离架构对比")


def iceberg() -> str:
    o = [t(175, 13, "Iceberg：一棵元数据树", 12, "middle", NAVY, 700), t(540, 13, "Delta Lake：一本有序流水账", 12, "middle", NAVY, 700)]
    o.append(box(95, 22, 160, 26, "目录：当前指针", fill=WARM, stroke=VERM) + arrow(175, 48, 175, 58))
    o.append(box(95, 58, 160, 26, "元数据文件（模式、快照）", size=10) + arrow(175, 84, 175, 94))
    o.append(box(95, 94, 160, 26, "清单列表（每快照一份）", size=10))
    for x in (30, 200):
        o.append(arrow(175, 120, x + 60, 132) + box(x, 132, 120, 26, "清单（文件＋统计）", size=10))
        for j in (0, 1):
            o.append(arrow(x + 60, 158, x + 27 + j * 66, 170) + box(x - 2 + j * 66, 170, 58, 22, "Parquet", size=9.5, fill="#f1f3f5", stroke=GREY))
    o.append(t(175, 208, "提交 = 原子地替换最上面那个指针", 10, "middle", MUTED))
    for i, s in enumerate(("000…00.json　建表", "000…01.json　＋文件 A、B", "000…02.json　−文件 A，＋文件 C", "……", "约每 10 条：检查点（Parquet）", "_last_checkpoint")):
        hot = i == 2
        o.append(f'<rect x="425" y="{24 + i * 23}" width="230" height="19" fill="{WARM if hot else PALE}" stroke="{VERM if hot else BLUE}" rx="2"/>' + t(434, 37.5 + i * 23, s, 10))
    o.append(arrow(540, 163, 540, 170))
    for j in range(3):
        o.append(box(425 + j * 80, 170, 70, 22, "Parquet", size=9.5, fill="#f1f3f5", stroke=GREY))
    o.append(t(540, 208, "提交 = 抢先写下下一条编号的日志", 10, "middle", MUTED))
    return dia(700, 212, "".join(o), "Iceberg 元数据树与 Delta 事务日志对比")


def catalog() -> str:
    o = []
    for i, n in enumerate(("Spark / Databricks", "Snowflake", "Trino / Starburst", "DuckDB", "AI 智能体（MCP）")):
        o.append(box(10 + i * 138, 4, 128, 26, n, size=10.5) + arrow(74 + i * 138, 30, 74 + i * 138, 47))
    o.append(f'<rect x="10" y="48" width="680" height="62" fill="{WARM}" stroke="{VERM}" stroke-width="1.4" rx="3"/>')
    o.append(t(350, 66, "目录：每个引擎都必须先敲的那扇门", 12.5, "middle", NAVY, 700))
    for i, (a, b) in enumerate((("名字 → 指针", "表在哪里、当前版本"), ("提交仲裁", "谁的写入算数"), ("权限与策略", "谁能看哪一行哪一列"), ("短期凭证", "临时发放存储钥匙"), ("血缘与语义", "数据从哪来、什么意思"))):
        o.append(t(78 + i * 136, 84, a, 10.5, "middle", INK, 700) + t(78 + i * 136, 99, b, 9.3, "middle", MUTED))
    o.append(arrow(350, 110, 350, 123) + box(10, 124, 680, 24, "对象存储中的 Iceberg / Delta 表（文件开放、可移植）", fill="#f1f3f5", stroke=GREY, size=11))
    return dia(700, 150, "".join(o), "目录作为控制点")


def kafka() -> str:
    o = [box(0, 40, 84, 30, "生产者", "订单、点击", size=10.5)]
    for p in range(3):
        y = 16 + p * 32
        o.append(arrow(84, 55, 112, y + 11) + t(392, y + 15, f"分区 {p}", 9.3, color=MUTED))
        for i in range(10):
            o.append(f'<rect x="{116 + i * 27}" y="{y + 2}" width="25" height="18" fill="{PALE if i < 7 else WARM}" stroke="{BLUE if i < 7 else VERM}" stroke-width=".8"/>' + t(128.5 + i * 27, y + 15, i, 9.3, "middle"))
    o.append(box(464, 6, 232, 40, "消费组 A：实时风控", "每个分区都读到 9，几乎无延迟", size=10.5) + box(464, 58, 232, 40, "消费组 B：写入湖仓", "每个分区读到 6，橙色三格还没读", size=10.5) + arrow(430, 44, 463, 28) + arrow(430, 66, 463, 78))
    
    o.append(t(250, 122, "日志只追加、可重放；消费者各自记住读到哪里（偏移量），互不影响", 10, "middle", MUTED))
    return dia(700, 128, "".join(o), "Kafka 分区日志与消费组")


def hnsw() -> str:
    o = []
    layers = [("顶层：少量“高速公路”节点", 14, [(120, 0), (330, 0)]), ("中层：主干道", 62, [(90, 0), (190, 0), (280, 0), (370, 0)]),
              ("底层：全部向量", 110, [(60, 0), (110, 0), (160, 0), (205, 0), (250, 0), (295, 0), (340, 0), (390, 0)])]
    path = [(120, 14), (330, 14), (370, 62), (340, 110)]
    for n, y, pts in layers:
        o.append(f'<rect x="30" y="{y - 11}" width="390" height="24" fill="#f4f7fa"/>')
        for a, b in zip(pts, pts[1:]):
            o.append(f'<line x1="{a[0]}" y1="{y}" x2="{b[0]}" y2="{y}" stroke="#a9b6c2"/>')
        for x, _ in pts:
            o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{BLUE}" stroke="#fff" stroke-width="1.5"/>')
        o.append(t(432, y + 4, n, 10.5))
    for a, b in ((path[0], path[1]), (path[1], path[2]), (path[2], path[3])):
        o.append(arrow(a[0] + 6, a[1] + (4 if a[1] != b[1] else 0), b[0] - (6 if a[1] == b[1] else 0), b[1] - (7 if a[1] != b[1] else 0), VERM))
    o.append(f'<circle cx="340" cy="110" r="6.5" fill="{VERM}" stroke="#fff" stroke-width="1.5"/>')
    o.append(t(432, 128, "橙色：从远处快速逼近最近邻", 10, color=MUTED))
    return dia(700, 134, "".join(o), "HNSW 分层图检索示意")


def agent_path() -> str:
    xs = [("AI 智能体", "提问：上季度\n华东净收入？", PALE, BLUE), ("MCP 服务器", "统一接口\n带用户身份", PALE, BLUE), ("语义层", "“净收入”的\n唯一定义", WARM, VERM),
          ("目录", "权限、脱敏\n行级过滤、审计", WARM, VERM), ("查询引擎", "生成并执行\nSQL", PALE, BLUE), ("开放表", "Iceberg / Delta\n对象存储", "#f1f3f5", GREY)]
    o = []
    for i, (a, b, c, d) in enumerate(xs):
        o.append(box(i * 118, 6, 104, 62, a, b, c, d, 11.5, 9.5))
        if i:
            o.append(arrow(i * 118 - 13, 37, i * 118, 37))
    o.append(f'<path d="M 642 70 v 16 h -590 v -14" fill="none" stroke="{MUTED}" stroke-width="1.3" stroke-dasharray="4 3"/><polygon points="52,69 48,76 56,76" fill="{MUTED}"/>')
    o.append(t(350, 100, "结果＋引用＋审计记录原路返回；橙色两层决定答案对不对、能不能给", 10, "middle", MUTED))
    return dia(700, 106, "".join(o), "智能体访问企业数据的受治理路径")


def value_shift() -> str:
    lay = [("智能体与应用", "争夺中", "↑", 5), ("语义层与业务含义", "上升", "↑", 5), ("目录与治理", "上升", "↑", 5), ("计算引擎", "竞争加剧，部分开源化", "→", 3),
           ("表格式与文件格式", "已开放，难以单独收费", "↓", 1), ("对象存储与裸算力", "规模大，单价持续承压", "↓", 2)]
    o = [t(0, 12, "层级", 10.5, weight=700, color=MUTED), t(190, 12, "定价权（作者判断，示意）", 10.5, weight=700, color=MUTED), t(430, 12, "方向", 10.5, weight=700, color=MUTED)]
    for i, (a, b, d, n) in enumerate(lay):
        y = 20 + i * 23
        o.append(f'<line x1="0" x2="700" y1="{y + 21}" y2="{y + 21}" stroke="{GRID}"/>' + t(0, y + 14, a, 11.5, weight=700, color=NAVY))
        for k in range(5):
            o.append(f'<rect x="{190 + k * 34}" y="{y + 4}" width="31" height="12" fill="{(VERM if n >= 5 else BLUE) if k < n else "#e6ebf0"}"/>')
        o.append(t(430, y + 14, f"{d}　{b}", 11))
    return dia(700, 162, "".join(o), "技术栈各层的定价权变化示意")


def trends() -> str:
    pts = [("T1 智能体成为主要消费者", 3, 2, 0), ("T2 引擎收敛", 3, 1.5, 0), ("T3 目录攫取价值", 3, 1, 0), ("T4 GPU 数据处理", 2, 2, 0), ("T5 非结构化数据可查询", 3, 1.5, 1),
           ("T6 主权数据", 2.5, 1.5, 0), ("T7 语义成为控制点", 2.5, 1.5, 1), ("T8 整合与 IPO", 3, 1.5, 2), ("T9 智能体按用量计费", 3, 2, 1), ("T10 对象存储底座", 3, 1, 1)]
    X = {1: 95, 1.5: 285, 2: 495}
    Y = {3: 20, 2.5: 104, 2: 158}
    o = []
    for x, w, n in ((90, 180, "近期"), (280, 200, "近期 → 中期"), (490, 200, "中期")):
        o.append(f'<rect x="{x}" y="4" width="{w}" height="184" fill="#f4f7fa"/>' + t(x + w / 2, 202, n, 11, "middle", NAVY, 700))
    for y, n in ((46, "可能性：高"), (118, "中到高"), (170, "中")):
        o.append(t(82, y + 4, n, 10.5, "end", NAVY, 700))
    for y in (90, 144):
        o.append(f'<line x1="90" x2="690" y1="{y}" y2="{y}" stroke="#fff" stroke-width="3"/>')
    for n, p, tm, k in pts:
        x, y = X[tm], Y[p] + k * 22
        w = 172 if tm == 1 else 192
        o.append(f'<rect x="{x}" y="{y - 10}" width="{w}" height="19" rx="9.5" fill="{VERM if p == 3 else BLUE}"/>' + t(x + w / 2, y + 3.6, n, 10, "middle", "#fff", 700))
    return dia(700, 208, "".join(o), "2026 至 2032 年十大趋势的可能性与时间")


def everpure_stack() -> str:
    lay = [("7　智能体与应用", "Agentforce、Genie、CoWork、Palantir AIP", "合作伙伴的领地", 0), ("6　语义与 AI 数据准备", "语义层、向量、检索、KV 缓存", "部分：Data Stream、PureKVA、MCP 接口", 1),
           ("5　计算引擎", "Spark、Snowflake、Trino、ClickHouse", "合作伙伴的领地", 0), ("4　目录与表格式", "Unity、Horizon/Polaris、Iceberg、Delta", "集成：OpenSharing 连接器（私有预览）", 1),
           ("3　元数据智能", "发现、分类、敏感度标签", "Data Intelligence（原 1touch）", 2), ("2　数据服务与控制平面", "复制、快照、Kubernetes 数据", "Enterprise Data Cloud、Portworx", 2),
           ("1　对象、文件与块存储", "湖仓一体的底座", "FlashBlade、FlashArray", 2)]
    o = [t(6, 12, "数据栈层级", 10.5, weight=700, color=MUTED), t(196, 12, "这一层是什么", 10.5, weight=700, color=MUTED), t(446, 12, "Everpure 公开可见的位置", 10.5, weight=700, color=MUTED)]
    for i, (a, b, c, s) in enumerate(lay):
        y = 19 + i * 25
        o.append(f'<rect x="0" y="{y}" width="436" height="22" fill="#f1f5f9"/>' + t(6, y + 15, a, 11, weight=700, color=NAVY) + t(196, y + 15, b, 10))
        fill = {0: "#f1f5f9", 1: "#fbd9bd", 2: VERM}[s]
        o.append(f'<rect x="440" y="{y}" width="260" height="22" fill="{fill}"/>' + t(446, y + 15, c, 10.5, color="#fff" if s == 2 else INK, weight=700 if s else 400))
    o.append(f'<rect x="196" y="199" width="12" height="10" fill="{VERM}"/>' + t(212, 208, "核心位置", 10) + f'<rect x="276" y="199" width="12" height="10" fill="#fbd9bd"/>' + t(292, 208, "部分触及或通过集成", 10))
    return dia(700, 213, "".join(o), "Everpure 在数据栈中的公开位置")


DIAGRAMS = {k: v for k, v in globals().items() if callable(v) and k in
            ("btree_lsm", "row_col", "decouple", "iceberg", "catalog", "kafka", "hnsw", "agent_path", "value_shift", "trends", "everpure_stack")}
