# -*- coding: utf-8 -*-
"""
考研数学（数一 / 数二可切换）必背考点数据 Part 1：高等数学第 1 章 ~ 第 10 章
scope: 'both' (数一/数二公共) | 'math1' (仅数一) | 'math2_hot' (公共但数二超高频)
"""

MATH_CHAPTERS_PART1 = [
    # ==================== 第 1 章 ====================
    {
        "id": 1,
        "subject": "高等数学",
        "scope": "both",
        "color": "#2563EB",
        "chapterNum": "第1章",
        "title": "函数极限、等价无穷小替换与连续性",
        "examWeight": "🔥🔥 数一/数二开篇必考 · 计算大题基础",
        "estMinutes": 28,
        "summary": "牢记八大等价无穷小与泰勒展开求极限，掌握 1^∞ 型秒杀公式、两个重要极限证明及间断点分类。",
        "points": [
            {
                "id": "m1_1",
                "title": "考研必背等价无穷小替换表（x → 0）与 1^∞ 型速算",
                "priority": "must",
                "scope": "both",
                "content": "求 $0/0$、$\\infty/\\infty$、$1^\\infty$ 未定式极限是考研第一道大题常客。乘除因子可直接等价替换；加减项仅在替换后不抵消为 0（或用泰勒展开到首个非零项）时可用。",
                "formulas": [
                    {"name": "一阶等价无穷小（x→0）", "latex": "\\sin x \\sim \\tan x \\sim \\arcsin x \\sim \\arctan x \\sim \\ln(1+x) \\sim e^x-1 \\sim x", "note": "同时记 (1+x)^α - 1 ~ αx，a^x - 1 ~ x ln a"},
                    {"name": "二阶与三阶高频等价无穷小（极易考！）", "latex": "1-\\cos x \\sim \\frac{1}{2}x^2, \\quad x-\\sin x \\sim \\frac{1}{6}x^3, \\quad \\tan x - x \\sim \\frac{1}{3}x^3, \\quad \\tan x - \\sin x \\sim \\frac{1}{2}x^3", "note": "还有 x - ln(1+x) ~ x²/2，arcsin x - x ~ x³/6，x - arctan x ~ x³/3"},
                    {"name": "1^∞ 型未定式三步秒杀公式", "latex": "\\lim u(x)^{v(x)} = e^{\\lim [u(x)-1]v(x)} \\quad (\\text{当 } u\\to 1,\\; v\\to\\infty)", "note": "考研几乎年年考！先凑 1^∞ 再直接算指数 lim(u-1)v"}
                ],
                "derivation": [
                    "【$1^\\infty$ 型秒杀公式推导】将幂指函数指数化：$u(x)^{v(x)} = e^{v(x)\\ln u(x)} = e^{v(x)\\ln[1+(u(x)-1)]}$。",
                    "因 $u(x)\\to 1$，令 $t=u(x)-1\\to 0$，由等价无穷小 $\\ln(1+t)\\sim t$，得 $v(x)\\ln u(x)\\sim v(x)[u(x)-1]$。",
                    "由指数函数连续性，立得 $\\lim u(x)^{v(x)} = e^{\\lim [u(x)-1]v(x)}$。"
                ],
                "proof": [],
                "pitfall": "致命坑：在加减法中盲目等价替换（如 $\\frac{\\tan x - \\sin x}{x^3}$ 若把 $\\tan x$ 和 $\\sin x$ 都换成 $x$ 会误得 0！必须展开到 $x^3$ 阶或提取公因式 $\\tan x(1-\\cos x)$）。"
            },
            {
                "id": "m1_2",
                "title": "数列极限夹逼准则、单调有界准则与 Stolz 定理",
                "priority": "must",
                "scope": "both",
                "content": "求 $n$ 项和极限用夹逼准则或定积分定义；求递推数列 $x_{n+1}=f(x_n)$ 极限必用单调有界准则（先证有界、再证单调、最后令 $n\\to\\infty$ 解方程 $A=f(A)$）。",
                "formulas": [
                    {"name": "单调有界收敛定理", "latex": "\\text{单调递增且有上界 (或单调递减且有下界)} \\implies \\lim_{n\\to\\infty} x_n = A \\text{ 存在}", "note": "证明递推数列极限压轴大题核心框架"},
                    {"name": "定积分定义求 n 项和极限", "latex": "\\lim_{n\\to\\infty}\\frac{1}{n}\\sum_{k=1}^{n} f\\!\\left(\\frac{k}{n}\\right) = \\int_{0}^{1} f(x)\\,dx", "note": "核心特征：提取 1/n 后余下部分全为 k/n 的函数"}
                ],
                "derivation": [],
                "proof": [
                    "【第一重要极限 $\\lim_{x\\to 0}\\frac{\\sin x}{x}=1$ 严谨证明】",
                    "设 $0<x<\\frac{\\pi}{2}$，在单位圆中比较三角形面积、扇形面积与外切直角三角形面积：",
                    "$\\frac{1}{2}\\sin x < \\frac{1}{2}x < \\frac{1}{2}\\tan x \\implies \\cos x < \\frac{\\sin x}{x} < 1$。",
                    "因 $\\frac{\\sin x}{x}$ 与 $\\cos x$ 均为偶函数，该不等式对 $x\\in(-\\frac{\\pi}{2},0)$ 亦成立。又 $\\lim_{x\\to 0}\\cos x = 1$，由夹逼准则立得 $\\lim_{x\\to 0}\\frac{\\sin x}{x}=1$，证毕。"
                ],
                "pitfall": "区分第一类间断点（左右极限均存在：可去/跳跃）与第二类间断点（至少一侧极限不存在：无穷/振荡）；连续必极限存在且等于函数值。"
            }
        ],
        "examples": [
            {
                "id": "me1_1",
                "title": "1^∞ 型与泰勒展开综合求极限",
                "tag": "数一/数二高频",
                "question": "计算极限 $L = \\lim_{x\\to 0} \\left(\\frac{\\sin x}{x}\\right)^{\\frac{1}{x^2}}$。",
                "hint": "先判断为 $1^\\infty$ 型，直接套用 $e^{\\lim (u-1)v}$ 公式，再用 $x-\\sin x \\sim \\frac{1}{6}x^3$！",
                "steps": [
                    "当 $x\\to 0$ 时，$\\frac{\\sin x}{x}\\to 1$，$\\frac{1}{x^2}\\to\\infty$，确认为 $1^\\infty$ 型。",
                    "套用秒杀公式，求指数部分：$A = \\lim_{x\\to 0}\\left(\\frac{\\sin x}{x} - 1\\right)\\cdot\\frac{1}{x^2} = \\lim_{x\\to 0}\\frac{\\sin x - x}{x^3}$。",
                    "由三阶等价无穷小 $x-\\sin x\\sim\\frac{1}{6}x^3$（或泰勒 $\\sin x = x - \\frac{x^3}{6} + o(x^3)$），得 $A = -\\frac{1}{6}$。",
                    "故原极限 $L = e^{-1/6}$。"
                ],
                "answer": "$e^{-1/6}$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq1_1",
                "prompt": "当 $x\\to 0$ 时，等价无穷小 $\\tan x - \\sin x$ 等价于：",
                "options": ["$\\frac{1}{2}x^3$", "$\\frac{1}{3}x^3$", "$\\frac{1}{6}x^3$", "$x^3$"],
                "answerIdx": 0,
                "explain": "$\\tan x - \\sin x = \\tan x(1-\\cos x) \\sim x\\cdot\\frac{1}{2}x^2 = \\frac{1}{2}x^3$。"
            },
            {
                "id": "mfq1_2",
                "prompt": "对于 $1^\\infty$ 型未定式 $\\lim u(x)^{v(x)}$（$u\\to 1, v\\to\\infty$），其等价转化公式为：",
                "options": [
                    "$e^{\\lim [u(x)-1]v(x)}$",
                    "$e^{\\lim u(x)v(x)}$",
                    "$e^{\\lim [1-u(x)]v(x)}$",
                    "$\\lim [u(x)-1]v(x)$"
                ],
                "answerIdx": 0,
                "explain": "指数化后利用 $\\ln u = \\ln[1+(u-1)]\\sim u-1$，得 $e^{\\lim[u(x)-1]v(x)}$。"
            }
        ]
    },

    # ==================== 第 2 章 ====================
    {
        "id": 2,
        "subject": "高等数学",
        "scope": "both",
        "color": "#2563EB",
        "chapterNum": "第2章",
        "title": "一元函数微分学：导数定义、高阶导数与隐/参函数求导",
        "examWeight": "🔥 核心必考 · 高阶导数/参数方程二阶导必考",
        "estMinutes": 24,
        "summary": "掌握导数定义凑极限、莱布尼茨高阶求导公式、参数方程二阶导公式及反函数二阶导公式。",
        "points": [
            {
                "id": "m2_1",
                "title": "导数定义、莱布尼茨公式与常见 n 阶导数公式",
                "priority": "must",
                "scope": "both",
                "content": "可导必连续，连续不一定可导（如 $|x|$ 在 $0$ 处）；一元函数中可导与可微完全等价。高阶导数常结合莱布尼茨公式或泰勒展开系数秒算。",
                "formulas": [
                    {"name": "莱布尼茨（Leibniz）n 阶导公式", "latex": "(uv)^{(n)} = \\sum_{k=0}^{n} C_n^k u^{(n-k)} v^{(k)}", "note": "常令多项式为 v(x)，只需展开前 2~3 项！"},
                    {"name": "常用基本初等函数 n 阶导", "latex": "(\\sin ax)^{(n)} = a^n\\sin\\!\\left(ax+\\frac{n\\pi}{2}\\right), \\quad \\left(\\frac{1}{ax+b}\\right)^{(n)} = \\frac{(-1)^n n!\\,a^n}{(ax+b)^{n+1}}", "note": "ln(ax+b) 的 n 阶导 = (-1)^(n-1)(n-1)! a^n / (ax+b)^n"},
                    {"name": "参数方程二阶导公式（超级高频！）", "latex": "\\frac{dy}{dx}=\\frac{y'(t)}{x'(t)}, \\quad \\frac{d^2 y}{dx^2}=\\frac{y''(t)x'(t)-y'(t)x''(t)}{[x'(t)]^3}", "note": "分母是 [x'(t)]³，切勿忘记再除以 x'(t)！"}
                ],
                "derivation": [
                    "【参数方程二阶导推导】设 $y_x' = \\frac{y'(t)}{x'(t)}$。",
                    "再次对 $x$ 求导时需由链式法则先对 $t$ 求导再乘 $\\frac{dt}{dx}=\\frac{1}{x'(t)}$：",
                    "$\\frac{d^2 y}{dx^2} = \\frac{d}{dt}\\!\\left(\\frac{y'(t)}{x'(t)}\\right)\\cdot\\frac{1}{x'(t)} = \\frac{y''(t)x'(t)-y'(t)x''(t)}{[x'(t)]^2}\\cdot\\frac{1}{x'(t)} = \\frac{y''(t)x'(t)-y'(t)x''(t)}{[x'(t)]^3}$。"
                ],
                "proof": [
                    "【反函数二阶导公式证明】设 $y=f(x)$ 与 $x=\\varphi(y)$ 互为反函数且 $f'(x)\\ne 0$。",
                    "一阶导：$\\varphi'(y) = \\frac{dx}{dy} = \\frac{1}{f'(x)}$。",
                    "对 $y$ 再次求导（注意 $x$ 是 $y$ 的函数）：$\\varphi''(y) = \\frac{d}{dx}\\!\\left(\\frac{1}{f'(x)}\\right)\\cdot\\frac{dx}{dy} = \\frac{-f''(x)}{[f'(x)]^2}\\cdot\\frac{1}{f'(x)} = -\\frac{f''(x)}{[f'(x)]^3}$，证毕。"
                ],
                "pitfall": "绝对值函数 $f(x)=|x-a|\\varphi(x)$ 在 $x=a$ 处可导的充要条件是 $\\varphi(a)=0$（此时 $f'(a)=0$）！"
            }
        ],
        "examples": [
            {
                "id": "me2_1",
                "title": "莱布尼茨公式求乘积函数高阶导数",
                "tag": "高频计算",
                "question": "设 $y = x^2 e^{2x}$，求 $y^{(n)}$ 及 $y^{(10)}(0)$。",
                "hint": "令 $v=x^2$（仅 0,1,2 阶导非零），$u=e^{2x}$（$u^{(k)}=2^k e^{2x}$），套用莱布尼茨展开前 3 项。",
                "steps": [
                    "令 $u=e^{2x}, v=x^2$，则 $v'=2x, v''=2, v^{(k)}=0\\;(k\\ge 3)$。",
                    "由莱布尼茨公式：$y^{(n)} = C_n^0 (2^n e^{2x})x^2 + C_n^1 (2^{n-1}e^{2x})(2x) + C_n^2 (2^{n-2}e^{2x})(2)$。",
                    "化简：$y^{(n)} = 2^{n-2}e^{2x}\\big[4x^2 + 4nx + n(n-1)\\big]$。",
                    "代入 $n=10, x=0$：$y^{(10)}(0) = 2^8\\cdot 1\\cdot (10\\times 9) = 256\\times 90 = 23040$。"
                ],
                "answer": "$y^{(n)}=2^{n-2}e^{2x}[4x^2+4nx+n(n-1)]$，$y^{(10)}(0)=23040$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq2_1",
                "prompt": "参数方程 $x=x(t), y=y(t)$ 的二阶导数 $\\frac{d^2y}{dx^2}$ 等于：",
                "options": [
                    "$\\frac{y''(t)x'(t)-y'(t)x''(t)}{[x'(t)]^3}$",
                    "$\\frac{y''(t)x'(t)-y'(t)x''(t)}{[x'(t)]^2}$",
                    "$\\frac{y''(t)}{x''(t)}$",
                    "$\\frac{x''(t)y'(t)-x'(t)y''(t)}{[x'(t)]^3}$"
                ],
                "answerIdx": 0,
                "explain": "第二次对 $x$ 求导时需再乘 $\\frac{dt}{dx}=\\frac{1}{x'(t)}$，故分母必为 $[x'(t)]^3$！"
            },
            {
                "id": "mfq2_2",
                "prompt": "设 $y=f(x)$ 与 $x=\\varphi(y)$ 互为反函数，则 $\\varphi''(y)$ 等于：",
                "options": [
                    "$-\\frac{f''(x)}{[f'(x)]^3}$",
                    "$\\frac{1}{f''(x)}$",
                    "$-\\frac{f''(x)}{[f'(x)]^2}$",
                    "$\\frac{f''(x)}{[f'(x)]^3}$"
                ],
                "answerIdx": 0,
                "explain": "对 $\\frac{1}{f'(x)}$ 关于 $y$ 求导得 $-\\frac{f''(x)}{[f'(x)]^2}\\cdot\\frac{dx}{dy}=-\\frac{f''(x)}{[f'(x)]^3}$。"
            }
        ]
    },

    # ==================== 第 3 章 ====================
    {
        "id": 3,
        "subject": "高等数学",
        "scope": "both",
        "color": "#2563EB",
        "chapterNum": "第3章",
        "title": "微分中值定理、泰勒展开与导数应用",
        "examWeight": "🔥🔥 考研证明题压轴王 · 必背泰勒 8 大展开",
        "estMinutes": 30,
        "summary": "掌握罗尔/拉格朗日/柯西/泰勒四大中值定理的证明与应用，熟背 6 个常用麦克劳林展开式及极值/拐点/渐近线判别。",
        "points": [
            {
                "id": "m3_1",
                "title": "四大微分中值定理与拉格朗日定理证明",
                "priority": "must",
                "scope": "both",
                "content": "中值定理证明题的核心是构造满足罗尔定理的辅助函数 $F(x)$（积分还原法/微分方程法），或对双中值问题分组应用柯西/拉格朗日中值定理。",
                "formulas": [
                    {"name": "拉格朗日与柯西中值定理", "latex": "f(b)-f(a)=f'(\\xi)(b-a), \\quad \\frac{f(b)-f(a)}{g(b)-g(a)}=\\frac{f'(\\xi)}{g'(\\xi)}", "note": "闭区间连续、开区间可导，ξ∈(a,b)"},
                    {"name": "带拉格朗日余项的泰勒公式（证高阶导压轴）", "latex": "f(x)=\\sum_{k=0}^{n}\\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k + \\frac{f^{(n+1)}(\\xi)}{(n+1)!}(x-x_0)^{n+1}", "note": "证明题出现 f''(ξ) 且给端点与中点值时，必在中间点展泰勒！"}
                ],
                "derivation": [],
                "proof": [
                    "【拉格朗日中值定理严谨证明】",
                    "构造辅助函数（曲线与割线的垂直差）：$F(x) = f(x) - f(a) - \\frac{f(b)-f(a)}{b-a}(x-a)$。",
                    "验证罗尔定理三条件：① $F(x)$ 在 $[a,b]$ 连续；② 在 $(a,b)$ 可导，且 $F'(x)=f'(x)-\\frac{f(b)-f(a)}{b-a}$；③ $F(a)=0$，$F(b)=0$。",
                    "由罗尔定理，至少存在一点 $\\xi\\in(a,b)$ 使 $F'(\\xi)=0$，即 $f'(\\xi)=\\frac{f(b)-f(a)}{b-a}$，证毕。"
                ],
                "pitfall": "辅助函数构造秘籍：遇 $f'(\\xi)+\\lambda f(\\xi)=0$ 构造 $e^{\\lambda x}f(x)$；遇 $f'(\\xi)g(\\xi)+f(\\xi)g'(\\xi)=0$ 构造 $f(x)g(x)$；遇 $f'(\\xi)g(\\xi)-f(\\xi)g'(\\xi)=0$ 构造 $\\frac{f(x)}{g(x)}$！"
            },
            {
                "id": "m3_2",
                "title": "6 大必背麦克劳林（泰勒）展开式（x → 0）",
                "priority": "must",
                "scope": "both",
                "content": "求高阶极限、求高阶导数 $f^{(n)}(0)$、数一幂级数展开全部依赖以下 6 条黄金公式，必须滚瓜烂熟！",
                "formulas": [
                    {"name": "指数与对数展开", "latex": "e^x = 1+x+\\frac{x^2}{2!}+\\frac{x^3}{3!}+\\cdots+\\frac{x^n}{n!}+o(x^n), \\quad \\ln(1+x)=x-\\frac{x^2}{2}+\\frac{x^3}{3}-\\cdots", "note": "ln(1+x) 分母无阶乘，正负交替！"},
                    {"name": "正弦与余弦展开", "latex": "\\sin x = x - \\frac{x^3}{3!} + \\frac{x^5}{5!} - \\cdots, \\quad \\cos x = 1 - \\frac{x^2}{2!} + \\frac{x^4}{4!} - \\cdots", "note": "奇函数全奇次幂，偶函数全偶次幂"},
                    {"name": "广义二项式与 1/(1-x) 展开", "latex": "(1+x)^\\alpha = 1+\\alpha x + \\frac{\\alpha(\\alpha-1)}{2!}x^2 + \\cdots, \\quad \\frac{1}{1-x}=1+x+x^2+\\cdots\\;(|x|<1)", "note": "arctan x = x - x³/3 + x⁵/5 - ...（无阶乘！）"}
                ],
                "derivation": [
                    "【$\\arctan x$ 展开推导】由 $\\frac{1}{1+t^2} = 1 - t^2 + t^4 - t^6 + \\cdots\\;(|t|<1)$。",
                    "两边从 $0$ 到 $x$ 逐项积分即得：$\\arctan x = \\int_0^x \\frac{dt}{1+t^2} = x - \\frac{x^3}{3} + \\frac{x^5}{5} - \\cdots$。"
                ],
                "proof": [],
                "pitfall": "拐点必是点坐标 $(x_0, f(x_0))$，判断拐点看 $f''(x)$ 在 $x_0$ 左右两侧是否变号（不可导点也可能成为极值点或拐点）！"
            }
        ],
        "examples": [
            {
                "id": "me3_1",
                "title": "用泰勒公式证明二阶导数不等式",
                "tag": "中值证明压轴",
                "question": "设 $f(x)$ 在 $[0,1]$ 上二阶可导，且 $f(0)=f(1)=0$，$\\min_{x\\in[0,1]} f(x) = -1$。证明：存在 $\\xi\\in(0,1)$ 使得 $f''(\\xi)\\ge 8$。",
                "hint": "设最小值点为 $c\\in(0,1)$，则 $f(c)=-1$ 且 $f'(c)=0$！在 $c$ 点向 $0$ 和 $1$ 分别做一阶泰勒展开！",
                "steps": [
                    "因 $f(0)=f(1)=0$ 且最小值为 $-1<0$，故最小值必在内部点 $c\\in(0,1)$ 取到，由费马引理知 $f'(c)=0$。",
                    "在 $x_0=c$ 处分别对 $x=0$ 和 $x=1$ 展一阶泰勒公式：",
                    "$0 = f(0) = f(c) + f'(c)(0-c) + \\frac{f''(\\xi_1)}{2}(0-c)^2 = -1 + \\frac{1}{2}f''(\\xi_1)c^2 \\Rightarrow f''(\\xi_1)=\\frac{2}{c^2}$。",
                    "$0 = f(1) = f(c) + f'(c)(1-c) + \\frac{f''(\\xi_2)}{2}(1-c)^2 = -1 + \\frac{1}{2}f''(\\xi_2)(1-c)^2 \\Rightarrow f''(\\xi_2)=\\frac{2}{(1-c)^2}$。",
                    "由于 $c$ 与 $1-c$ 中必有一个 $\\le \\frac{1}{2}$，故 $\\frac{2}{c^2}$ 与 $\\frac{2}{(1-c)^2}$ 中必有一个 $\\ge \\frac{2}{(1/2)^2} = 8$，即存在 $\\xi$ 使 $f''(\\xi)\\ge 8$。"
                ],
                "answer": "在极小值点 $c$ 处向两端点展开泰勒即可得证 $f''(\\xi)\\ge 8$。"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq3_1",
                "prompt": "$\\ln(1+x)$ 在 $x=0$ 处的三阶麦克劳林展开式为：",
                "options": [
                    "$x - \\frac{x^2}{2} + \\frac{x^3}{3} + o(x^3)$",
                    "$x - \\frac{x^2}{2!} + \\frac{x^3}{3!} + o(x^3)$",
                    "$x + \\frac{x^2}{2} + \\frac{x^3}{3} + o(x^3)$",
                    "$1 - \\frac{x^2}{2} + \\frac{x^3}{3} + o(x^3)$"
                ],
                "answerIdx": 0,
                "explain": "$\\ln(1+x)$ 展开分母是 $n$（没有阶乘！），且符号从 $+x$ 开始正负交替。"
            },
            {
                "id": "mfq3_2",
                "prompt": "证明存在 $\\xi$ 使 $f'(\\xi) + 2f(\\xi) = 0$ 时，最标准的罗尔辅助函数应构造为：",
                "options": [
                    "$F(x) = e^{2x}f(x)$",
                    "$F(x) = e^{-2x}f(x)$",
                    "$F(x) = x^2 f(x)$",
                    "$F(x) = f(x) + 2x$"
                ],
                "answerIdx": 0,
                "explain": "$[e^{2x}f(x)]' = e^{2x}[f'(x)+2f(x)]$，令其为 0 即得结论。"
            }
        ]
    },

    # ==================== 第 4 章 ====================
    {
        "id": 4,
        "subject": "高等数学",
        "scope": "both",
        "color": "#2563EB",
        "chapterNum": "第4章",
        "title": "不定积分、定积分、华里士点火公式与反常积分",
        "examWeight": "🔥🔥 必考计算大题 · 点火公式/区间再现/变限积分",
        "estMinutes": 28,
        "summary": "掌握变上限积分求导、区间再现对称技巧、华里士（点火）公式推导及 p-积分反常审敛标尺。",
        "points": [
            {
                "id": "m4_1",
                "title": "定积分核心技巧：变限求导、区间再现与华里士点火公式",
                "priority": "must",
                "scope": "both",
                "content": "变上限积分求导与华里士点火公式几乎每年必考；区间再现 $t=a+b-x$ 可把复杂被积函数化腐朽为神奇。",
                "formulas": [
                    {"name": "变限积分求导公式（必背！）", "latex": "\\frac{d}{dx}\\int_{\\varphi_1(x)}^{\\varphi_2(x)} f(t)\\,dt = f[\\varphi_2(x)]\\varphi_2'(x) - f[\\varphi_1(x)]\\varphi_1'(x)", "note": "若被积函数含 x（如 f(x-t)），必须先换元把 x 移出被积函数！"},
                    {"name": "华里士（点火）公式", "latex": "I_n = \\int_{0}^{\\frac{\\pi}{2}}\\sin^n x\\,dx = \\int_{0}^{\\frac{\\pi}{2}}\\cos^n x\\,dx = \\begin{cases} \\frac{n-1}{n}\\cdot\\frac{n-3}{n-2}\\cdots\\frac{1}{2}\\cdot\\frac{\\pi}{2}, & n\\text{为偶} \\\\ \\frac{n-1}{n}\\cdot\\frac{n-3}{n-2}\\cdots\\frac{2}{3}\\cdot 1, & n\\text{为奇} \\end{cases}", "note": "偶次乘 π/2，奇次乘 1；[0,π] 上 sin^n x 是其 2 倍！"},
                    {"name": "区间再现公式（对称化简神器）", "latex": "\\int_a^b f(x)\\,dx = \\int_a^b f(a+b-x)\\,dx = \\frac{1}{2}\\int_a^b [f(x)+f(a+b-x)]\\,dx", "note": "特别地 ∫[0,π] x f(sin x)dx = (π/2)∫[0,π] f(sin x)dx"}
                ],
                "derivation": [
                    "【点火公式递推推导】对 $I_n=\\int_0^{\\pi/2}\\sin^{n-1}x\\cdot\\sin x\\,dx$ 分部积分：",
                    "$I_n = \\Big[-\\sin^{n-1}x\\cos x\\Big]_0^{\\pi/2} + (n-1)\\int_0^{\\pi/2}\\sin^{n-2}x\\cos^2 x\\,dx = (n-1)(I_{n-2}-I_n)$。",
                    "移项得 $n I_n = (n-1)I_{n-2} \\Rightarrow I_n = \\frac{n-1}{n}I_{n-2}$，配合初值 $I_0=\\frac{\\pi}{2}, I_1=1$ 递归展开即得点火公式。"
                ],
                "proof": [
                    "【积分第一中值定理证明】设 $f(x)$ 在 $[a,b]$ 连续，记其最小、最大值为 $m, M$。",
                    "由积分保号性：$m(b-a)\\le \\int_a^b f(x)\\,dx \\le M(b-a) \\implies m \\le \\frac{1}{b-a}\\int_a^b f(x)\\,dx \\le M$。",
                    "由闭区间连续函数介值定理，必存在 $\\xi\\in[a,b]$ 使 $f(\\xi)=\\frac{1}{b-a}\\int_a^b f(x)\\,dx$，证毕。"
                ],
                "pitfall": "变限积分大坑：对 $\\int_0^x (x-t)f(t)dt$ 求导，先拆为 $x\\int_0^x f(t)dt - \\int_0^x tf(t)dt$ 再按乘法求导，直接得 $\\int_0^x f(t)dt$！"
            },
            {
                "id": "m4_2",
                "title": "两类反常积分收敛的 p-判别标尺（数一/数二高频）",
                "priority": "must",
                "scope": "both",
                "content": "选择/填空高频考反常积分敛散性，牢记无穷区间与无界瑕点处 $p$ 的大小方向恰好相反！",
                "formulas": [
                    {"name": "无穷限反常积分标尺", "latex": "\\int_a^{+\\infty} \\frac{dx}{x^p} \\;(a>0):\\quad p>1\\text{ 收敛},\\quad p\\le 1\\text{ 发散}", "note": "无穷远处要衰减够快，故 p > 1 收敛"},
                    {"name": "瑕积分（无界点 x=a）标尺", "latex": "\\int_a^b \\frac{dx}{(x-a)^p}:\\quad p<1\\text{ 收敛},\\quad p\\ge 1\\text{ 发散}", "note": "有限瑕点处不能炸太快，故 p < 1 收敛！"}
                ],
                "derivation": [
                    "当 $p\\ne 1$ 时 $\\int \\frac{dx}{x^p}=\\frac{x^{1-p}}{1-p}$：$x\\to+\\infty$ 时需 $1-p<0\\iff p>1$ 才收敛；$x\\to 0^+$ 时需 $1-p>0\\iff p<1$ 才收敛。"
                ],
                "proof": [],
                "pitfall": "区间同时含瑕点 0 和 $+\\infty$（如 $\\int_0^{+\\infty}\\frac{dx}{x^p(1+x)^q}$）时，必须拆成 $\\int_0^1 + \\int_1^{+\\infty}$，两端同时收敛才算收敛！"
            }
        ],
        "examples": [
            {
                "id": "me4_1",
                "title": "区间再现 + 点火公式秒杀复杂定积分",
                "tag": "高频计算",
                "question": "计算定积分 $I = \\int_0^{\\pi} \\frac{x\\sin^3 x}{1+\\cos^2 x}\\,dx$。",
                "hint": "被积函数形如 $x\\cdot f(\\sin x)$，先用区间再现消掉分子里的 $x$，再凑微分 $d(\\cos x)$！",
                "steps": [
                    "由区间再现性质 $\\int_0^{\\pi} x f(\\sin x)dx = \\frac{\\pi}{2}\\int_0^{\\pi} f(\\sin x)dx$，得 $I = \\frac{\\pi}{2}\\int_0^{\\pi}\\frac{\\sin^3 x}{1+\\cos^2 x}\\,dx$。",
                    "令 $u = \\cos x$（$du=-\\sin x\\,dx$），$x\\in[0,\\pi]\\Rightarrow u\\in[1,-1]$，利用偶函数对称：",
                    "$I = \\frac{\\pi}{2}\\int_{-1}^{1}\\frac{1-u^2}{1+u^2}\\,du = \\pi\\int_0^1 \\left(\\frac{2}{1+u^2} - 1\\right)du$。",
                    "积分得 $I = \\pi\\big[2\\arctan u - u\\big]_0^1 = \\pi\\left(\\frac{\\pi}{2} - 1\\right)$。"
                ],
                "answer": "$\\frac{\\pi^2}{2} - \\pi$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq4_1",
                "prompt": "华里士点火公式 $\\int_0^{\\frac{\\pi}{2}} \\sin^4 x\\,dx$ 等于：",
                "options": ["$\\frac{3\\pi}{16}$", "$\\frac{3}{8}$", "$\\frac{3\\pi}{8}$", "$\\frac{\\pi}{8}$"],
                "answerIdx": 0,
                "explain": "$n=4$ 为偶数：$\\frac{3}{4}\\cdot\\frac{1}{2}\\cdot\\frac{\\pi}{2} = \\frac{3\\pi}{16}$。"
            },
            {
                "id": "mfq4_2",
                "prompt": "关于两类反常积分 $\\int_1^{+\\infty}\\frac{dx}{x^p}$ 与 $\\int_0^1\\frac{dx}{x^q}$，两者均收敛的条件是：",
                "options": ["$p>1$ 且 $q<1$", "$p<1$ 且 $q>1$", "$p>1$ 且 $q>1$", "$p\\ge 1$ 且 $q\\le 1$"],
                "answerIdx": 0,
                "explain": "口诀“大远小近”：无穷远点要 $p>1$，有限瑕点要 $q<1$！"
            }
        ]
    },

    # ==================== 第 5 章 ====================
    {
        "id": 5,
        "subject": "高等数学",
        "scope": "both",
        "color": "#2563EB",
        "chapterNum": "第5章",
        "title": "定积分几何与物理应用、弧长与曲率公式（数二超高频）",
        "examWeight": "🔥 数二超高频必考 · 旋转体/弧长/侧面积/形心",
        "estMinutes": 22,
        "summary": "牢记旋转体体积（圆盘法/柱壳法）、曲线弧长、旋转体侧面积、形心坐标与曲率半径公式——数二每年必出大题或填空！",
        "points": [
            {
                "id": "m5_1",
                "title": "旋转体体积、弧长、侧面积与曲率公式全集",
                "priority": "must",
                "scope": "both",
                "content": "几何应用核心是微元法。注意区分绕 x 轴旋转体积与绕 y 轴旋转的柱壳法，以及旋转体侧面积一定要乘弧长微元 $ds$！",
                "formulas": [
                    {"name": "绕 x 轴与绕 y 轴旋转体积（圆盘法 & 柱壳法）", "latex": "V_x = \\pi\\int_a^b y^2\\,dx, \\quad V_y = 2\\pi\\int_a^b x|y|\\,dx \\;(0\\le a<b)", "note": "柱壳法 Vy = 2π∫x|y|dx 绕 y 轴超省事！"},
                    {"name": "曲线弧长与旋转体侧面积", "latex": "ds = \\sqrt{1+(y')^2}\\,dx, \\quad S_x = 2\\pi\\int_a^b |y|\\sqrt{1+(y')^2}\\,dx", "note": "参数方程弧微元 ds = √[(x')²+(y')²]dt"},
                    {"name": "曲率与曲率半径公式（数二极高频）", "latex": "K = \\frac{|y''|}{[1+(y')^2]^{3/2}}, \\quad R = \\frac{1}{K}", "note": "平面区域形心：x̄ = (∬x dσ)/A，ȳ = (∬y dσ)/A"}
                ],
                "derivation": [
                    "【柱壳法公式推导】在 $[x, x+dx]$ 上取高为 $y(x)$、宽为 $dx$ 的窄矩形绕 y 轴旋转一周，形成半径 $x$、壁厚 $dx$、高 $y(x)$ 的薄圆筒。",
                    "展开薄圆筒得体积微元 $dV = 2\\pi x\\cdot y(x)\\cdot dx$，在 $[a,b]$ 积分即得 $V_y = 2\\pi\\int_a^b x y(x)\\,dx$。"
                ],
                "proof": [],
                "pitfall": "超高频坑：算旋转体侧面积 $S_x$ 时，容易漏掉 $\\sqrt{1+(y')^2}$ 而误写成 $2\\pi\\int y\\,dx$；算水压力 $dF=\\rho g h(x) dA$ 注意水深 $h(x)$ 是距液面的距离！"
            }
        ],
        "examples": [
            {
                "id": "me5_1",
                "title": "求平面图形绕 y 轴旋转体体积与形心横坐标",
                "tag": "数二高频大题",
                "question": "由曲线 $y=\\sin x\\;(0\\le x\\le\\pi)$ 与 $x$ 轴围成的平面图形 $D$，求 $D$ 绕 $y$ 轴旋转一周所得旋转体的体积 $V_y$。",
                "hint": "直接用柱壳法 $V_y = 2\\pi\\int_0^\\pi x\\sin x\\,dx$，一步分部积分秒出！",
                "steps": [
                    "应用柱壳法公式：$V_y = 2\\pi\\int_0^\\pi x\\sin x\\,dx$。",
                    "利用区间再现或分部积分：$\\int_0^\\pi x\\sin x\\,dx = \\big[-x\\cos x\\big]_0^\\pi + \\int_0^\\pi\\cos x\\,dx = \\pi + 0 = \\pi$。",
                    "故 $V_y = 2\\pi \\cdot \\pi = 2\\pi^2$。"
                ],
                "answer": "$V_y = 2\\pi^2$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq5_1",
                "prompt": "曲线 $y=f(x)$ 在某点处的曲率公式 $K$ 为：",
                "options": [
                    "$\\frac{|y''|}{[1+(y')^2]^{3/2}}$",
                    "$\\frac{|y''|}{[1+(y')^2]^{1/2}}$",
                    "$\\frac{|y'|}{[1+(y'')^2]^{3/2}}$",
                    "$\\frac{y''}{1+(y')^2}$"
                ],
                "answerIdx": 0,
                "explain": "分母是 $[1+(y')^2]^{3/2}$，分子带绝对值 $|y''|$。"
            },
            {
                "id": "mfq5_2",
                "prompt": "曲线 $y=f(x)\\ge 0\\;(a\\le x\\le b)$ 绕 $x$ 轴旋转一周形成的侧面积公式 $S_x$ 为：",
                "options": [
                    "$2\\pi\\int_a^b y\\sqrt{1+(y')^2}\\,dx$",
                    "$\\pi\\int_a^b y^2\\,dx$",
                    "$2\\pi\\int_a^b y\\,dx$",
                    "$2\\pi\\int_a^b x\\sqrt{1+(y')^2}\\,dx$"
                ],
                "answerIdx": 0,
                "explain": "旋转侧面积微元为周长 $2\\pi y$ 乘以弧长微元 $ds=\\sqrt{1+(y')^2}dx$。"
            }
        ]
    },

    # ==================== 第 6 章 ====================
    {
        "id": 6,
        "subject": "高等数学",
        "scope": "both",
        "color": "#2563EB",
        "chapterNum": "第6章",
        "title": "常微分方程：一阶线性、二阶常系数与欧拉方程",
        "examWeight": "🔥🔥 数一/数二必考大题 · 通解公式必背",
        "estMinutes": 26,
        "summary": "牢记一阶线性非齐次通解公式推导、二阶常系数齐次特征根三种情况与非齐次特解设法，数一额外掌握欧拉方程。",
        "points": [
            {
                "id": "m6_1",
                "title": "一阶线性微分方程通解公式与伯努利方程",
                "priority": "must",
                "scope": "both",
                "content": "一阶微分方程中，若 $y$ 与 $y'$ 均是一次项直接套通解公式；若关于 $y$ 非线性可尝试把 $x$ 看成 $y$ 的函数化为 $\\frac{dx}{dy}+P(y)x=Q(y)$！",
                "formulas": [
                    {"name": "一阶线性非齐次方程通解公式（必背！）", "latex": "y'+P(x)y=Q(x) \\implies y = e^{-\\int P(x)dx}\\left(\\int Q(x)e^{\\int P(x)dx}\\,dx + C\\right)", "note": "牢记“外负内正”！C 务必留在括号里面！"},
                    {"name": "伯努利方程换元（数一/数二均需掌握）", "latex": "y'+P(x)y=Q(x)y^n \\xrightarrow{z=y^{1-n}} \\frac{1}{1-n}z'+P(x)z=Q(x)", "note": "两边同除 y^n 后令 z = y^(1-n) 化为一阶线性"}
                ],
                "derivation": [
                    "【常数变易法推导通解】先解对应齐次方程 $\\frac{dy}{y}=-P(x)dx \\implies y = Ce^{-\\int P(x)dx}$。",
                    "令常数 $C$ 变为函数 $u(x)$：$y = u(x)e^{-\\int P(x)dx}$，求导代入原方程得：",
                    "$u'(x)e^{-\\int P(x)dx} - u(x)P(x)e^{-\\int P(x)dx} + P(x)u(x)e^{-\\int P(x)dx} = Q(x)$。",
                    "消去中间两项得 $u'(x)=Q(x)e^{\\int P(x)dx}$，积分得 $u(x)=\\int Q(x)e^{\\int P(x)dx}dx+C$，回代即证。"
                ],
                "proof": [],
                "pitfall": "超级高频错漏：计算 $e^{\\int P(x)dx}$ 时不必加绝对值和常数，但通解括号里的 $+C$ 千万不能写到括号外面！"
            },
            {
                "id": "m6_2",
                "title": "二阶常系数线性微分方程与欧拉方程（欧拉仅数一）",
                "priority": "must",
                "scope": "both",
                "content": "二阶常系数方程 $y''+py'+qy=f(x)$ 先解特征方程 $r^2+pr+q=0$ 求齐次通解，再按右端形式设特解 $y^*$。",
                "formulas": [
                    {"name": "特征方程三类齐次通解", "latex": "\\begin{cases} r_1\\ne r_2: & C_1 e^{r_1 x}+C_2 e^{r_2 x} \\\\ r_1=r_2: & (C_1+C_2 x)e^{r_1 x} \\\\ \\alpha\\pm\\beta i: & e^{\\alpha x}(C_1\\cos\\beta x+C_2\\sin\\beta x) \\end{cases}", "note": "结构定理：非齐次通解 = 齐次通解 + 非齐次特解"},
                    {"name": "非齐次特解设法（含重根因子 x^k）", "latex": "f(x)=e^{\\lambda x}P_m(x) \\implies y^* = x^k Q_m(x)e^{\\lambda x}", "note": "k 为 λ 作为特征根的重数（0, 1 或 2）"},
                    {"name": "【仅数一】欧拉方程变量代换", "latex": "x^2 y''+pxy'+qy=f(x) \\xrightarrow{x=e^t\\;(x>0)} D(D-1)y + pDy + qy = f(e^t)", "note": "其中 D = d/dt，化为常系数微分方程"}
                ],
                "derivation": [
                    "【欧拉方程换元推导（数一）】令 $x=e^t$（$t=\\ln x$），则 $\\frac{dy}{dx}=\\frac{1}{x}\\frac{dy}{dt} \\Rightarrow xy'=Dy$。",
                    "再次求导：$y''=\\frac{d}{dx}\\!\\left(\\frac{1}{x}Dy\\right)=-\\frac{1}{x^2}Dy+\\frac{1}{x^2}D^2 y \\Rightarrow x^2 y''=D(D-1)y$。"
                ],
                "proof": [],
                "pitfall": "若已知非齐次方程 3 个线性无关解 $y_1, y_2, y_3$，则 $y_2-y_1$ 与 $y_3-y_1$ 是齐次方程的两个线性无关解，通解为 $y_1 + C_1(y_2-y_1) + C_2(y_3-y_1)$！"
            }
        ],
        "examples": [
            {
                "id": "me6_1",
                "title": "二阶常系数非齐次方程（含重根共振）求解",
                "tag": "数一/数二必考",
                "question": "求微分方程 $y'' - 2y' + y = 2e^x$ 的通解。",
                "hint": "特征根 $r_1=r_2=1$ 为二重根，右端 $\\lambda=1$ 恰为二重特征根，故特解必乘 $x^2$！",
                "steps": [
                    "特征方程 $r^2 - 2r + 1 = (r-1)^2 = 0 \\Rightarrow r_1=r_2=1$，齐次通解 $Y = (C_1 + C_2 x)e^x$。",
                    "因 $\\lambda=1$ 是特征方程的二重根（$k=2$），设特解 $y^* = A x^2 e^x$。",
                    "求导：$(y^*)' = A(x^2+2x)e^x$，$(y^*)'' = A(x^2+4x+2)e^x$。",
                    "代入原方程：$(y^*)'' - 2(y^*)' + y^* = 2Ae^x = 2e^x \\Rightarrow A = 1$。",
                    "故通解为 $y = (C_1 + C_2 x + x^2)e^x$。"
                ],
                "answer": "$y = (C_1 + C_2 x + x^2)e^x$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq6_1",
                "prompt": "一阶线性非齐次微分方程 $y' + P(x)y = Q(x)$ 的通解公式是：",
                "options": [
                    "$y = e^{-\\int P(x)dx}\\left(\\int Q(x)e^{\\int P(x)dx}dx + C\\right)$",
                    "$y = e^{\\int P(x)dx}\\left(\\int Q(x)e^{-\\int P(x)dx}dx + C\\right)$",
                    "$y = e^{-\\int P(x)dx}\\int Q(x)e^{\\int P(x)dx}dx + C$",
                    "$y = e^{-\\int Q(x)dx}\\left(\\int P(x)e^{\\int Q(x)dx}dx + C\\right)$"
                ],
                "answerIdx": 0,
                "explain": "口诀“外负内正，常数 C 在括号内”！"
            },
            {
                "id": "mfq6_2",
                "prompt": "方程 $y'' - 4y' + 4y = e^{2x}$ 的一个特解形式应设为：",
                "options": ["$A x^2 e^{2x}$", "$A x e^{2x}$", "$A e^{2x}$", "$(Ax+B)e^{2x}$"],
                "answerIdx": 0,
                "explain": "特征根 $r_1=r_2=2$ 为二重根，与 $\\lambda=2$ 重合两次，故 $k=2$，设 $Ax^2 e^{2x}$。"
            }
        ]
    },

    # ==================== 第 7 章 ====================
    {
        "id": 7,
        "subject": "高等数学",
        "scope": "both",
        "color": "#2563EB",
        "chapterNum": "第7章",
        "title": "多元函数微分学：全微分、链式法则与极值",
        "examWeight": "🔥🔥 必考大题 · 隐函数/复合二阶偏导/条件极值",
        "estMinutes": 26,
        "summary": "掌握多元可微判别、复合函数二阶偏导链式法则、无条件极值 AC-B² 判别与拉格朗日乘数法。",
        "points": [
            {
                "id": "m7_1",
                "title": "多元函数可微性、全微分与隐函数求导公式",
                "priority": "must",
                "scope": "both",
                "content": "多元函数中“偏导存在”推不出“连续”，也推不出“可微”！偏导数连续 ⇒ 可微 ⇒ 连续且偏导存在。",
                "formulas": [
                    {"name": "全微分定义（可微充要判据）", "latex": "\\lim_{\\rho\\to 0}\\frac{\\Delta z - [f_x(x_0,y_0)\\Delta x + f_y(x_0,y_0)\\Delta y]}{\\sqrt{(\\Delta x)^2+(\\Delta y)^2}} = 0", "note": "检验分段点是否可微的唯一黄金定义！"},
                    {"name": "隐函数求导公式", "latex": "F(x,y,z)=0 \\implies \\frac{\\partial z}{\\partial x} = -\\frac{F_x'}{F_z'}, \\quad \\frac{\\partial z}{\\partial y} = -\\frac{F_y'}{F_z'}", "note": "负号千万别丢！或用全微分不变性 dF=0 秒算"}
                ],
                "derivation": [
                    "【隐函数求导推导】对 $F(x,y,z)=0$ 两边取全微分：$F_x'dx + F_y'dy + F_z'dz = 0$。",
                    "解出 $dz = -\\frac{F_x'}{F_z'}dx - \\frac{F_y'}{F_z'}dy$，与 $dz=\\frac{\\partial z}{\\partial x}dx+\\frac{\\partial z}{\\partial y}dy$ 对比系数即得。"
                ],
                "proof": [],
                "pitfall": "复合函数二阶偏导 $f_{12}''$ 的记号 $f_1'$ 仍是对原两个中间变量的函数，再次求导时必须对两个中间变量分别用链式法则！"
            },
            {
                "id": "m7_2",
                "title": "二元无条件极值（AC-B²判别）与拉格朗日乘数法",
                "priority": "must",
                "scope": "both",
                "content": "求无条件极值先解驻点 $f_x=0, f_y=0$，再算二阶偏导 $A=f_{xx}, B=f_{xy}, C=f_{yy}$；求条件极值构造拉格朗日函数。",
                "formulas": [
                    {"name": "二元极值充分条件（AC - B² 判别）", "latex": "\\begin{cases} AC-B^2>0,\\; A<0 \\implies \\text{极大值} \\\\ AC-B^2>0,\\; A>0 \\implies \\text{极小值} \\\\ AC-B^2<0 \\implies \\text{非极值} \\end{cases}", "note": "AC - B² = 0 时失效，须回归极值定义直接判断！"},
                    {"name": "条件极值拉格朗日函数", "latex": "L(x,y,\\lambda) = f(x,y) + \\lambda \\varphi(x,y), \\quad L_x'=L_y'=L_\\lambda'=0", "note": "闭区域最值 = 内部驻点 + 边界条件极值 统一比较"}
                ],
                "derivation": [],
                "proof": [
                    "【AC-B² 判别法由来（二元泰勒二次型证明）】",
                    "在驻点 $(x_0,y_0)$ 处 $f_x=f_y=0$，二阶泰勒展开得：$\\Delta z = \\frac{1}{2}\\big(A h^2 + 2Bhk + C k^2\\big) + o(\\rho^2)$。",
                    "配方（设 $A\\ne 0$）：$Ah^2+2Bhk+Ck^2 = A\\left(h+\\frac{B}{A}k\\right)^2 + \\frac{AC-B^2}{A}k^2$。",
                    "可见当 $AC-B^2>0$ 时，二次型恒与 $A$ 同号：$A>0$ 恒正（极小值），$A<0$ 恒负（极大值）；当 $AC-B^2<0$ 时二次型不定号，非极值，证毕。"
                ],
                "pitfall": "若 $f(x,y)$ 含不可导点（如尖点 $\\sqrt{x^2+y^2}$），极值也可能在偏导不存在的点取到！"
            }
        ],
        "examples": [
            {
                "id": "me7_1",
                "title": "求二元函数的无条件极值",
                "tag": "必考计算",
                "question": "求函数 $f(x,y) = x^3 - y^3 + 3x^2 + 3y^2 - 9x$ 的极值。",
                "hint": "解 $f_x=0, f_y=0$ 找出所有 4 个驻点，逐一检验 $AC-B^2$。",
                "steps": [
                    "求一阶偏导：$f_x = 3x^2+6x-9 = 3(x+3)(x-1)=0 \\Rightarrow x=1$ 或 $x=-3$；$f_y = -3y^2+6y = -3y(y-2)=0 \\Rightarrow y=0$ 或 $y=2$。",
                    "得四个驻点：$(1,0),(1,2),(-3,0),(-3,2)$。二阶偏导：$A=6x+6, B=0, C=-6y+6$。",
                    "① $(1,0)$：$A=12, C=6, AC-B^2=72>0, A>0 \\Rightarrow$ 极小值 $f(1,0)=-5$。",
                    "② $(-3,2)$：$A=-12, C=-6, AC-B^2=72>0, A<0 \\Rightarrow$ 极大值 $f(-3,2)=31$。",
                    "③ $(1,2)$ 与 $(-3,0)$ 处 $AC-B^2=-72<0$，均非极值。"
                ],
                "answer": "极小值 $f(1,0)=-5$，极大值 $f(-3,2)=31$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq7_1",
                "prompt": "驻点处 $A=f_{xx}, B=f_{xy}, C=f_{yy}$，使函数取得极大值的充分条件是：",
                "options": [
                    "$AC-B^2>0$ 且 $A<0$",
                    "$AC-B^2>0$ 且 $A>0$",
                    "$AC-B^2<0$ 且 $A<0$",
                    "$B^2-AC>0$ 且 $A<0$"
                ],
                "answerIdx": 0,
                "explain": "须满足正定/负定判别 $AC-B^2>0$，且 $A<0$ 时开口向下为极大值。"
            },
            {
                "id": "mfq7_2",
                "prompt": "由方程 $F(x,y,z)=0$ 确定的隐函数 $z=z(x,y)$，其偏导数 $\\frac{\\partial z}{\\partial x}$ 等于：",
                "options": ["$-\\frac{F_x'}{F_z'}$", "$\\frac{F_x'}{F_z'}$", "$-\\frac{F_z'}{F_x'}$", "$\\frac{F_y'}{F_z'}$"],
                "answerIdx": 0,
                "explain": "隐函数求导公式必带负号，且待求因变量 $z$ 的偏导在分母！"
            }
        ]
    },

    # ==================== 第 8 章 ====================
    {
        "id": 8,
        "subject": "高等数学",
        "scope": "both",
        "color": "#2563EB",
        "chapterNum": "第8章",
        "title": "二重积分：极坐标变换、交换积分次序与对称性",
        "examWeight": "🔥🔥 数一/数二每年必考 10~12 分计算大题",
        "estMinutes": 24,
        "summary": "掌握直角/极坐标面积微元 r dr dθ、交换积分次序、奇偶对称与轮换对称性秒杀二重积分。",
        "points": [
            {
                "id": "m8_1",
                "title": "极坐标变换、偏心圆与对称性（奇偶 + 轮换）",
                "priority": "must",
                "scope": "both",
                "content": "遇圆形域、扇形域或被积函数含 $x^2+y^2$、$y/x$ 时果断转极坐标；计算前永远先看积分区域对称性！",
                "formulas": [
                    {"name": "极坐标变换公式（千万别漏掉 r！）", "latex": "\\iint_D f(x,y)\\,dxdy = \\iint_D f(r\\cos\\theta, r\\sin\\theta)\\, r\\,drd\\theta", "note": "常见偏心圆 x²+y²≤2ax ⇔ r≤2a cosθ，θ∈[-π/2, π/2]"},
                    {"name": "轮换对称性（区域关于 y=x 对称）", "latex": "\\iint_D f(x,y)\\,d\\sigma = \\iint_D f(y,x)\\,d\\sigma = \\frac{1}{2}\\iint_D [f(x,y)+f(y,x)]\\,d\\sigma", "note": "专治复杂分式被积函数（如 x²/(x²+y²) 直接变 1/2！）"}
                ],
                "derivation": [
                    "【极坐标雅可比行列式推导】设 $x=r\\cos\\theta, y=r\\sin\\theta$。",
                    "计算雅可比行列式：$J = \\frac{\\partial(x,y)}{\\partial(r,\\theta)} = \\begin{vmatrix}\\cos\\theta & -r\\sin\\theta \\\\ \\sin\\theta & r\\cos\\theta\\end{vmatrix} = r(\\cos^2\\theta+\\sin^2\\theta) = r$。",
                    "故面积微元 $dxdy = |J|\\,drd\\theta = r\\,drd\\theta$。"
                ],
                "proof": [],
                "pitfall": "若区域 $D$ 关于 $x$ 轴对称，看被积函数关于 $y$ 的奇偶性（奇零偶倍）；关于 $y$ 轴对称，看关于 $x$ 的奇偶性——别搞反！"
            }
        ],
        "examples": [
            {
                "id": "me8_1",
                "title": "对称性 + 极坐标速算偏心圆二重积分",
                "tag": "必考大题",
                "question": "计算二重积分 $I = \\iint_D (x^2 + y^2 + y)\\,dxdy$，其中 $D = \\{(x,y) \\mid x^2+y^2 \\le 2x\\}$。",
                "hint": "$D$ 关于 $x$ 轴对称，$y$ 是 $y$ 的奇函数直接消为 0！剩余 $x^2+y^2$ 用极坐标 $r\\le 2\\cos\\theta$ 配合点火公式！",
                "steps": [
                    "区域 $D$ 为圆心 $(1,0)$、半径 $1$ 的圆，关于 $x$ 轴对称。因 $y$ 关于 $y$ 为奇函数，故 $\\iint_D y\\,d\\sigma = 0$。",
                    "剩余部分 $x^2+y^2$ 关于 $y$ 为偶函数，取上半圆 $\\theta\\in[0,\\frac{\\pi}{2}]$ 乘以 2。",
                    "转极坐标：$r\\in[0, 2\\cos\\theta]$，$I = 2\\int_0^{\\pi/2}d\\theta\\int_0^{2\\cos\\theta} r^2\\cdot r\\,dr = 2\\int_0^{\\pi/2} \\frac{(2\\cos\\theta)^4}{4}\\,d\\theta = 8\\int_0^{\\pi/2}\\cos^4\\theta\\,d\\theta$。",
                    "由点火公式：$I = 8\\cdot\\frac{3}{4}\\cdot\\frac{1}{2}\\cdot\\frac{\\pi}{2} = \\frac{3\\pi}{2}$。"
                ],
                "answer": "$\\frac{3\\pi}{2}$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq8_1",
                "prompt": "偏心圆区域 $x^2 + y^2 \\le 2ay\\;(a>0)$ 化为极坐标后的积分限为：",
                "options": [
                    "$0\\le\\theta\\le\\pi,\\; 0\\le r\\le 2a\\sin\\theta$",
                    "$-\\frac{\\pi}{2}\\le\\theta\\le\\frac{\\pi}{2},\\; 0\\le r\\le 2a\\sin\\theta$",
                    "$0\\le\\theta\\le 2\\pi,\\; 0\\le r\\le 2a\\sin\\theta$",
                    "$0\\le\\theta\\le\\pi,\\; 0\\le r\\le 2a\\cos\\theta$"
                ],
                "answerIdx": 0,
                "explain": "该圆位于上半平面 $y\\ge 0$，极角范围为 $0\\le\\theta\\le\\pi$，$r^2\\le 2ar\\sin\\theta\\Rightarrow r\\le 2a\\sin\\theta$。"
            },
            {
                "id": "mfq8_2",
                "prompt": "二重积分直角坐标转极坐标时，面积微元 $dxdy$ 等于：",
                "options": ["$r\\,drd\\theta$", "$drd\\theta$", "$r^2\\,drd\\theta$", "$\\frac{1}{r}\\,drd\\theta$"],
                "answerIdx": 0,
                "explain": "雅可比行列式 $J=r$，故 $dxdy = r\\,drd\\theta$。"
            }
        ]
    },

    # ==================== 第 9 章（仅数学一） ====================
    {
        "id": 9,
        "subject": "高等数学（仅数一）",
        "scope": "math1",
        "color": "#7C3AED",
        "chapterNum": "第9章",
        "title": "【仅数一】无穷级数：审敛法、幂级数收敛域与和函数",
        "examWeight": "🔥🔥 数学一必考压轴大题 · 幂级数求和/展开",
        "estMinutes": 28,
        "summary": "仅数学一考查！掌握正项/交错级数判别法、绝对/条件收敛、阿贝尔定理、幂级数收敛半径与逐项求导积分求和。",
        "points": [
            {
                "id": "m9_1",
                "title": "数项级数审敛法与绝对/条件收敛判别",
                "priority": "must",
                "scope": "math1",
                "content": "判断级数收敛先看一般项是否趋于 0（必要条件）；正项级数用比较/比值/根值；交错级数用莱布尼茨判别法。",
                "formulas": [
                    {"name": "比值与根值判别法（正项级数）", "latex": "\\rho = \\lim_{n\\to\\infty}\\frac{u_{n+1}}{u_n} \\;\\text{或}\\; \\lim_{n\\to\\infty}\\sqrt[n]{u_n}:\\quad \\rho<1\\text{ 收敛},\\; \\rho>1\\text{ 发散}", "note": "ρ=1 时失效，须改用比较或积分判别法"},
                    {"name": "莱布尼茨交错级数判别法", "latex": "\\sum_{n=1}^{\\infty}(-1)^{n-1}u_n:\\quad u_n\\ge u_{n+1}\\;\\text{且}\\;\\lim_{n\\to\\infty}u_n=0 \\implies \\text{收敛}", "note": "绝对收敛必收敛；条件收敛指 ∑u_n 收敛但 ∑|u_n| 发散"}
                ],
                "derivation": [],
                "proof": [
                    "【级数收敛必要条件 $\\lim_{n\\to\\infty}u_n=0$ 证明】",
                    "设级数 $\\sum_{n=1}^{\\infty}u_n$ 收敛于 $S$，即部分和数列 $\\lim_{n\\to\\infty}S_n = S$，同时也有 $\\lim_{n\\to\\infty}S_{n-1}=S$。",
                    "因一般项 $u_n = S_n - S_{n-1}$，两边取极限得 $\\lim_{n\\to\\infty}u_n = S - S = 0$，证毕。"
                ],
                "pitfall": "若 $\\sum u_n$ 绝对收敛、$\\sum v_n$ 条件收敛，则 $\\sum(u_n+v_n)$ 必条件收敛；两个条件收敛级数相加可能绝对收敛！"
            },
            {
                "id": "m9_2",
                "title": "幂级数收敛半径与逐项微积分求和函数",
                "priority": "must",
                "scope": "math1",
                "content": "求幂级数收敛域务必单独检验两个端点！求和函数核心套路：先导后积（消去分母上的 $n$）或先积后导（消去分子上的 $n$），归结到 $\\sum x^n = \\frac{1}{1-x}$。",
                "formulas": [
                    {"name": "收敛半径公式（标准型 ∑ a_n x^n）", "latex": "\\rho = \\lim_{n\\to\\infty}\\left|\\frac{a_{n+1}}{a_n}\\right|, \\quad R = \\frac{1}{\\rho}", "note": "缺项幂级数（如 ∑a_n x^(2n)）直接用比值法 |u_{n+1}/u_n|<1 最安全！"},
                    {"name": "幂级数核心母公式", "latex": "\\sum_{n=0}^{\\infty} x^n = \\frac{1}{1-x}, \\quad \\sum_{n=1}^{\\infty} nx^{n-1} = \\frac{1}{(1-x)^2}, \\quad \\sum_{n=1}^{\\infty} \\frac{x^n}{n} = -\\ln(1-x) \\;(|x|<1)", "note": "求和后务必回代检验 x=0 处的定义与端点连续性！"}
                ],
                "derivation": [
                    "【$\\sum_{n=1}^{\\infty} n x^{n-1} = \\frac{1}{(1-x)^2}$ 推导】在收敛区间 $(-1,1)$ 内，幂级数可逐项求导。",
                    "对 $\\sum_{n=0}^{\\infty} x^n = \\frac{1}{1-x}$ 两边求导即得 $\\sum_{n=1}^{\\infty} n x^{n-1} = \\frac{1}{(1-x)^2}$。"
                ],
                "proof": [],
                "pitfall": "阿贝尔定理高频选择：若 $\\sum a_n(x-x_0)^n$ 在 $x=x_1$ 处条件收敛，则 $x_1$ 必为收敛区间的端点，收敛半径 $R=|x_1-x_0|$！"
            }
        ],
        "examples": [
            {
                "id": "me9_1",
                "title": "求幂级数收敛域与和函数",
                "tag": "数一必考大题",
                "question": "求幂级数 $\\sum_{n=1}^{\\infty} \\frac{x^n}{n\\cdot 2^n}$ 的收敛域及和函数 $S(x)$。",
                "hint": "先求收敛半径 $R=2$ 并检验端点 $x=\\pm 2$；对 $S(x)$ 求导消去分母 $n$，化为等比级数后再积分！",
                "steps": [
                    "比值法：$\\lim_{n\\to\\infty}\\frac{|x|^{n+1}/[(n+1)2^{n+1}]}{|x|^n/(n2^n)} = \\frac{|x|}{2} < 1 \\Rightarrow |x|<2$。",
                    "端点检验：$x=2$ 为调和级数 $\\sum\\frac{1}{n}$（发散）；$x=-2$ 为交错调和级数 $\\sum\\frac{(-1)^n}{n}$（收敛）。故收敛域为 $[-2, 2)$。",
                    "在 $(-2,2)$ 内对 $S(x)$ 逐项求导：$S'(x) = \\sum_{n=1}^{\\infty}\\frac{x^{n-1}}{2^n} = \\frac{1/2}{1 - x/2} = \\frac{1}{2-x}$。",
                    "利用 $S(0)=0$ 积分还原：$S(x) = \\int_0^x \\frac{dt}{2-t} = -\\ln(2-x)+\\ln 2 = \\ln\\frac{2}{2-x}$，由阿贝尔定理在 $x=-2$ 处仍成立。"
                ],
                "answer": "收敛域 $[-2, 2)$，$S(x)=\\ln\\frac{2}{2-x}$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq9_1",
                "prompt": "若幂级数 $\\sum_{n=0}^{\\infty} a_n (x-1)^n$ 在 $x=-2$ 处条件收敛，则其收敛半径 $R$ 为：",
                "options": ["$3$", "$2$", "$1$", "$\\infty$"],
                "answerIdx": 0,
                "explain": "幂级数在收敛区间内部处处绝对收敛，故条件收敛点 $x=-2$ 必为端点，$R=|-2-1|=3$！"
            },
            {
                "id": "mfq9_2",
                "prompt": "当 $|x|<1$ 时，幂级数 $\\sum_{n=1}^{\\infty} n x^{n-1}$ 的和函数是：",
                "options": ["$\\frac{1}{(1-x)^2}$", "$\\frac{1}{1-x}$", "$\\frac{x}{(1-x)^2}$", "$-\\ln(1-x)$"],
                "answerIdx": 0,
                "explain": "对 $\\frac{1}{1-x}=\\sum_{n=0}^\\infty x^n$ 逐项求导即得 $\\frac{1}{(1-x)^2}$。"
            }
        ]
    },

    # ==================== 第 10 章（仅数学一） ====================
    {
        "id": 10,
        "subject": "高等数学（仅数一）",
        "scope": "math1",
        "color": "#7C3AED",
        "chapterNum": "第10章",
        "title": "【仅数一】三重积分与曲线曲面积分（格林/高斯/斯托克斯）",
        "examWeight": "🔥🔥 数学一压轴大题 · 三大经典积分公式必背",
        "estMinutes": 30,
        "summary": "仅数学一考查！彻底打通球面/柱面坐标、格林公式（含挖洞法）、高斯公式（补面法）与斯托克斯公式。",
        "points": [
            {
                "id": "m10_1",
                "title": "三重积分柱面/球面坐标与格林公式（路径无关）",
                "priority": "must",
                "scope": "math1",
                "content": "第二型平面曲线积分首选格林公式；若区域内存在奇点（如原点 $(0,0)$），务必用“挖小圆洞”法补出逆时针闭合边界！",
                "formulas": [
                    {"name": "球面坐标体积微元（数一必背）", "latex": "dv = r^2\\sin\\varphi\\,drd\\varphi d\\theta \\quad (0\\le\\varphi\\le\\pi,\\; 0\\le\\theta\\le 2\\pi)", "note": "球体区域或被积函数含 x²+y²+z² 首选球面坐标"},
                    {"name": "格林（Green）公式", "latex": "\\oint_{L^+} P\\,dx + Q\\,dy = \\iint_D \\left(\\frac{\\partial Q}{\\partial x} - \\frac{\\partial P}{\\partial y}\\right)dxdy", "note": "单连通域内路径无关 ⇔ ∂Q/∂x = ∂P/∂y！"}
                ],
                "derivation": [
                    "【保守场路径无关推论】若在单连通区域 $D$ 内恒有 $\\frac{\\partial Q}{\\partial x}=\\frac{\\partial P}{\\partial y}$，则由格林公式，对任意闭曲线 $L$ 均有 $\\oint_L Pdx+Qdy = \\iint 0\\,d\\sigma = 0$，从而曲线积分只与起终点有关，可改走水平+竖直折线秒算！"
                ],
                "proof": [],
                "pitfall": "格林公式方向口诀：“正向边界左手边是区域 D”（外边界逆时针，挖掉的内洞边界为顺时针！）。"
            },
            {
                "id": "m10_2",
                "title": "高斯公式（通量/散度）与斯托克斯公式（旋度）",
                "priority": "must",
                "scope": "math1",
                "content": "第二型曲面积分（对坐标的曲面积分）优先用高斯公式化为三重积分；若曲面不封闭则“补一块简单平面”，最后减去补面的积分！",
                "formulas": [
                    {"name": "高斯（Gauss）公式（数一必考压轴！）", "latex": "\\oiint_{\\Sigma_{\\text{外}}} P\\,dydz + Q\\,dzdx + R\\,dxdy = \\iiint_\\Omega \\left(\\frac{\\partial P}{\\partial x}+\\frac{\\partial Q}{\\partial y}+\\frac{\\partial R}{\\partial z}\\right)dv", "note": "括号内即为向量场散度 div A；若取内侧前面加负号！"},
                    {"name": "斯托克斯（Stokes）公式", "latex": "\\oint_\\Gamma P\\,dx+Q\\,dy+R\\,dz = \\iint_\\Sigma \\begin{vmatrix}\\cos\\alpha & \\cos\\beta & \\cos\\gamma \\\\ \\frac{\\partial}{\\partial x} & \\frac{\\partial}{\\partial y} & \\frac{\\partial}{\\partial z} \\\\ P & Q & R\\end{vmatrix}dS", "note": "空间闭曲线积分化为曲面积分，法向量按右手法则确定"}
                ],
                "derivation": [],
                "proof": [
                    "【第一型与第二型曲面积分转换公式推导】",
                    "设光滑曲面 $\\Sigma: z=z(x,y)$ 取上侧，其单位法向量为 $\\mathbf{n}=(\\cos\\alpha,\\cos\\beta,\\cos\\gamma) = \\frac{(-z_x', -z_y', 1)}{\\sqrt{1+z_x'^2+z_y'^2}}$。",
                    "因 $dS = \\sqrt{1+z_x'^2+z_y'^2}\\,dxdy$，两式相乘立得 $P\\,dydz+Q\\,dzdx+R\\,dxdy = (P\\cos\\alpha+Q\\cos\\beta+R\\cos\\gamma)\\,dS = (-Pz_x'-Qz_y'+R)\\,dxdy$，证毕。"
                ],
                "pitfall": "第一型（弧长/面积）积分可用曲面方程代入化简且无方向；第二型（坐标）积分有正负方向，且用高斯公式前务必检查是否有奇点需挖小球！"
            }
        ],
        "examples": [
            {
                "id": "me10_1",
                "title": "高斯公式（补面法）计算第二型曲面积分",
                "tag": "数一压轴真题",
                "question": "计算 $I = \\iint_\\Sigma x^3\\,dydz + y^3\\,dzdx + z^3\\,dxdy$，其中 $\\Sigma$ 为上半球面 $z=\\sqrt{1-x^2-y^2}$ 的上侧。",
                "hint": "补底面 $\\Sigma_1: z=0\\;(x^2+y^2\\le 1)$ 下侧构成封闭上半球体，用高斯公式后减去 $\\Sigma_1$ 上积分（恰为 0）！",
                "steps": [
                    "补圆盘 $\\Sigma_1: z=0\\;(x^2+y^2\\le 1)$ 取下侧，与 $\\Sigma$ 围成封闭上半球体 $\\Omega$。",
                    "在 $\\Sigma_1$ 上 $z=0, dz=0$，故 $\\iint_{\\Sigma_1} x^3dydz+y^3dzdx+0^3dxdy = 0$。",
                    "由高斯公式：$I = \\iiint_\\Omega 3(x^2+y^2+z^2)\\,dv$。",
                    "转球面坐标（上半球 $\\varphi\\in[0,\\frac{\\pi}{2}]$）：$I = 3\\int_0^{2\\pi}d\\theta\\int_0^{\\pi/2}\\sin\\varphi\\,d\\varphi\\int_0^1 r^2\\cdot r^2\\,dr = 3\\cdot 2\\pi\\cdot 1\\cdot\\frac{1}{5} = \\frac{6\\pi}{5}$。"
                ],
                "answer": "$\\frac{6\\pi}{5}$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq10_1",
                "prompt": "三维球面坐标变换中的体积微元 $dxdydz$ 等于：",
                "options": [
                    "$r^2\\sin\\varphi\\,drd\\varphi d\\theta$",
                    "$r\\sin\\varphi\\,drd\\varphi d\\theta$",
                    "$r^2\\cos\\varphi\\,drd\\varphi d\\theta$",
                    "$r\\,drd\\varphi d\\theta$"
                ],
                "answerIdx": 0,
                "explain": "球面坐标雅可比行列式为 $r^2\\sin\\varphi$（$\\varphi\\in[0,\\pi]$ 为天顶角）。"
            },
            {
                "id": "mfq10_2",
                "prompt": "单连通平面区域内，第二型曲线积分 $\\int_L P\\,dx + Q\\,dy$ 与路径无关的充要条件是：",
                "options": [
                    "$\\frac{\\partial Q}{\\partial x} = \\frac{\\partial P}{\\partial y}$",
                    "$\\frac{\\partial P}{\\partial x} = \\frac{\\partial Q}{\\partial y}$",
                    "$\\frac{\\partial P}{\\partial x} + \\frac{\\partial Q}{\\partial y} = 0$",
                    "$P = Q$"
                ],
                "answerIdx": 0,
                "explain": "由格林公式，被积函数 $\\frac{\\partial Q}{\\partial x}-\\frac{\\partial P}{\\partial y}\\equiv 0$ 时任意闭路积分为 0。"
            }
        ]
    }
]
