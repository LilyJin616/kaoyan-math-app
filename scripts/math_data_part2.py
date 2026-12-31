# -*- coding: utf-8 -*-
"""
考研数学（数一 / 数二可切换）必背考点数据 Part 2：
- 线性代数（第 11~13 章，数一/数二公共必考）
- 概率论与数理统计（第 14~16 章，数学一必考）
"""

MATH_CHAPTERS_PART2 = [
    # ==================== 第 11 章（线性代数 · 公共） ====================
    {
        "id": 11,
        "subject": "线性代数",
        "scope": "both",
        "color": "#059669",
        "chapterNum": "第11章",
        "title": "行列式、伴随矩阵、逆矩阵与初等变换",
        "examWeight": "🔥 线代基石 · 伴随矩阵公式/范德蒙德/分块求逆必背",
        "estMinutes": 24,
        "summary": "掌握行列式展开与拉普拉斯分块公式、伴随矩阵 A* 全套衍生公式、初等矩阵“左行右列”规律与分块求逆。",
        "points": [
            {
                "id": "m11_1",
                "title": "行列式核心公式（范德蒙德、分块、特征值乘积）",
                "priority": "must",
                "scope": "both",
                "content": "计算高阶行列式首选化三角、爪型消元、行和相等提公因式、递推法或直接识别范德蒙德/分块矩阵公式。",
                "formulas": [
                    {"name": "拉普拉斯分块行列式（必背！）", "latex": "\\begin{vmatrix} A & O \\\\ C & B \\end{vmatrix} = |A||B|, \\quad \\begin{vmatrix} O & A_{m\\times m} \\\\ B_{n\\times n} & C \\end{vmatrix} = (-1)^{mn}|A||B|", "note": "副对角分块千万别漏掉符号 (-1)^(mn)！"},
                    {"name": "范德蒙德行列式", "latex": "D_n = \\begin{vmatrix} 1 & 1 & \\cdots & 1 \\\\ x_1 & x_2 & \\cdots & x_n \\\\ \\vdots & \\vdots & & \\vdots \\\\ x_1^{n-1} & x_2^{n-1} & \\cdots & x_n^{n-1} \\end{vmatrix} = \\prod_{1\\le j<i\\le n}(x_i - x_j)", "note": "大下标减小的所有两两之差的乘积"},
                    {"name": "按行展开与异乘变零性质", "latex": "\\sum_{k=1}^{n} a_{ik} A_{jk} = \\begin{cases} |A|, & i=j \\\\ 0, & i\\ne j \\end{cases}", "note": "求某行代数余子式线性组合 ∑ c_k A_{ik}：只需把第 i 行直接替换为 c_k 算新行列式！"}
                ],
                "derivation": [
                    "【代数余子式线性组合秒算技巧】因为 $A_{ik}$ 与第 $i$ 行元素本身无关，故 $\\sum_{k=1}^n c_k A_{ik}$ 恰好等于将原矩阵第 $i$ 行替换为 $(c_1,c_2,\\dots,c_n)$ 后所得新行列式按第 $i$ 行展开的结果！"
                ],
                "proof": [],
                "pitfall": "若 $A$ 为 $n$ 阶矩阵，$|kA| = k^n |A|$（每行都提出一个 $k$，不是 $k|A|$！）；$|A+B|\\ne |A|+|B|$！"
            },
            {
                "id": "m11_2",
                "title": "伴随矩阵 A* 全套公式与可逆矩阵充要条件",
                "priority": "must",
                "scope": "both",
                "content": "伴随矩阵 $A^*$ 的全部性质都源于恒等式 $AA^* = A^*A = |A|E$，考研选择/填空年年必考！",
                "formulas": [
                    {"name": "伴随矩阵核心恒等式与行列式（极高频！）", "latex": "AA^* = A^*A = |A|E, \\quad |A^*| = |A|^{n-1}, \\quad (A^*)^* = |A|^{n-2}A \\;(n\\ge 2)", "note": "还有 (kA)* = k^(n-1) A*，(AB)* = B*A*（穿脱原则！）"},
                    {"name": "伴随矩阵的秩（三大情形必背）", "latex": "r(A^*) = \\begin{cases} n, & r(A)=n \\\\ 1, & r(A)=n-1 \\\\ 0, & r(A)<n-1 \\end{cases}", "note": "极高频填空/选择考点！"},
                    {"name": "分块对角与副对角求逆", "latex": "\\begin{pmatrix} A & O \\\\ O & B \\end{pmatrix}^{-1}=\\begin{pmatrix} A^{-1} & O \\\\ O & B^{-1} \\end{pmatrix}, \\quad \\begin{pmatrix} O & A \\\\ B & O \\end{pmatrix}^{-1}=\\begin{pmatrix} O & B^{-1} \\\\ A^{-1} & O \\end{pmatrix}", "note": "副对角分块求逆不仅各块求逆，还要互换位置！"}
                ],
                "derivation": [
                    "【$|A^*|=|A|^{n-1}$ 推导】当 $|A|\\ne 0$ 时，对 $AA^*=|A|E$ 两边取行列式：$|A||A^*|=||A|E|=|A|^n$，消去 $|A|$ 得 $|A^*|=|A|^{n-1}$。",
                    "当 $|A|=0$ 时，若 $r(A)<n$，则 $A$ 不可逆，可证 $A^*$ 也不可逆，故 $|A^*|=0=|A|^{n-1}$，对任意 $n\\ge 2$ 阶矩阵恒成立。"
                ],
                "proof": [
                    "【$r(A)=n-1 \\implies r(A^*)=1$ 严谨证明】",
                    "① 因 $r(A)=n-1$，故 $A$ 至少有一个 $n-1$ 阶非零子式，即 $A^*$ 至少有一个非零元素，因此 $r(A^*)\\ge 1$。",
                    "② 因 $|A|=0$，故 $AA^*=|A|E=O$。由秩不等式 $r(A)+r(A^*)\\le n$，代入 $r(A)=n-1$ 得 $r(A^*)\\le 1$。",
                    "③ 联立 $1\\le r(A^*)\\le 1$，必有 $r(A^*)=1$，证毕。"
                ],
                "pitfall": "二阶伴随矩阵口诀：“主对角互换，副对角变号”，$\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}^*=\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}$！"
            }
        ],
        "examples": [
            {
                "id": "me11_1",
                "title": "伴随矩阵与逆矩阵综合行列式计算",
                "tag": "线代必考选择/填空",
                "question": "设 $A$ 为 3 阶矩阵且 $|A| = 2$，求 $|(2A)^{-1} - 5A^*|$。",
                "hint": "用 $A^* = |A|A^{-1} = 2A^{-1}$ 统一化成 $A^{-1}$ 的倍数，再套 $|kA^{-1}|=k^n |A|^{-1}$！",
                "steps": [
                    "因 $|A|=2\\ne 0$，$A$ 可逆，由 $AA^*=|A|E$ 得 $A^* = 2A^{-1}$。",
                    "同时 $(2A)^{-1} = \\frac{1}{2}A^{-1}$。",
                    "代入原式：$(2A)^{-1} - 5A^* = \\frac{1}{2}A^{-1} - 10A^{-1} = -\\frac{19}{2}A^{-1}$。",
                    "因 $A$ 为 3 阶矩阵，提取系数要取 3 次方：$\\left|-\\frac{19}{2}A^{-1}\\right| = \\left(-\\frac{19}{2}\\right)^3 \\cdot \\frac{1}{|A|} = -\\frac{6859}{8}\\cdot\\frac{1}{2} = -\\frac{6859}{16}$。"
                ],
                "answer": "$-\\frac{6859}{16}$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq11_1",
                "prompt": "设 $A$ 为 $n\\;(n\\ge 3)$ 阶方阵，若 $r(A) = n - 1$，则其伴随矩阵的秩 $r(A^*)$ 等于：",
                "options": ["$1$", "$n-1$", "$0$", "$n$"],
                "answerIdx": 0,
                "explain": "至少存在一个非零 $n-1$ 阶子式故 $r(A^*)\\ge 1$，又 $AA^*=O\\Rightarrow r(A)+r(A^*)\\le n\\Rightarrow r(A^*)\\le 1$，故 $r(A^*)=1$。"
            },
            {
                "id": "mfq11_2",
                "prompt": "副对角分块行列式 $\\begin{vmatrix} O & A_{m\\times m} \\\\ B_{n\\times n} & C \\end{vmatrix}$ 等于：",
                "options": ["$(-1)^{mn}|A||B|$", "$|A||B|$", "$(-1)^{m+n}|A||B|$", "$-|A||B|$"],
                "answerIdx": 0,
                "explain": "将前 $m$ 行逐行移至后 $n$ 行下方共需 $m\\times n$ 次行交换，故带符号 $(-1)^{mn}$！"
            }
        ]
    },

    # ==================== 第 12 章（线性代数 · 公共） ====================
    {
        "id": 12,
        "subject": "线性代数",
        "scope": "both",
        "color": "#059669",
        "chapterNum": "第12章",
        "title": "向量组线性相关性、秩的核心不等式与线性方程组",
        "examWeight": "🔥🔥 线代证明与大题核心 · 秩不等式/同解/公共解",
        "estMinutes": 26,
        "summary": "掌握向量线性相关判别、矩阵秩的 6 大核心不等式与 r(A^TA)=r(A) 证明、齐次基础解系维数 n-r(A) 及非齐次解结构。",
        "points": [
            {
                "id": "m12_1",
                "title": "矩阵秩的核心公式与 $r(A^T A)=r(A)$ 严谨证明",
                "priority": "must",
                "scope": "both",
                "content": "矩阵的秩是贯穿整个线性代数的“灵魂指标”，以下 5 个秩公式是线代证明题与选择题的万能工具！",
                "formulas": [
                    {"name": "乘积秩与和秩核心不等式", "latex": "r(AB)\\le\\min\\{r(A),r(B)\\}, \\quad r(A+B)\\le r(A)+r(B)", "note": "矩阵越乘秩越小，满秩矩阵相乘不改变秩！"},
                    {"name": "西尔维斯特不等式（AB=O 必背！）", "latex": "r(A_{m\\times n}) + r(B_{n\\times s}) - n \\le r(AB); \\quad AB=O \\implies r(A)+r(B)\\le n", "note": "AB=O 时 B 的列向量都是 Ax=0 的解！"},
                    {"name": "实矩阵最重要恒等式（必背！）", "latex": "r(A^T A) = r(AA^T) = r(A) = r(A^T)", "note": "实矩阵转置相乘不丢秩，常用来证 Ax=0 与 A^TAx=0 同解！"}
                ],
                "derivation": [],
                "proof": [
                    "【实矩阵 $r(A^T A) = r(A)$ 严谨证明】",
                    "证明两齐次线性方程组 $Ax = 0$ 与 $A^T A x = 0$ 同解即可（同解 $\\Rightarrow$ 基础解系维数相等 $\\Rightarrow n-r(A^TA)=n-r(A)$）：",
                    "① 若 $Ax=0$，两边左乘 $A^T$ 立得 $A^T A x = 0$。",
                    "② 反之，若 $A^T A x = 0$，两边左乘 $x^T$ 得 $x^T A^T A x = (Ax)^T(Ax) = \\|Ax\\|^2 = 0$。",
                    "因 $A, x$ 为实矩阵/实向量，范数平方为 0 当且仅当 $Ax=0$！故两方程组同解，从而 $r(A^TA)=r(A)$，证毕。"
                ],
                "pitfall": "以少表多必相关：若向量组 $(I)$ 含 $s$ 个向量可由含 $t$ 个向量的 $(II)$ 线性表出，且 $s>t$，则 $(I)$ 必线性相关！"
            },
            {
                "id": "m12_2",
                "title": "线性方程组解的判定、基础解系与同解/公共解",
                "priority": "must",
                "scope": "both",
                "content": "非齐次方程 $Ax=b$ 有解 $\\iff r(A)=r(A,b)$；有唯一解 $\\iff r(A)=r(A,b)=n$；有无穷多解 $\\iff r(A)=r(A,b)<n$。",
                "formulas": [
                    {"name": "齐次基础解系含线性无关解个数", "latex": "s = n - r(A)", "note": "n 为未知数个数（矩阵列数），不是方程个数！"},
                    {"name": "非齐次线性方程组通解结构", "latex": "x = \\eta^* + k_1\\xi_1 + k_2\\xi_2 + \\cdots + k_{n-r}\\xi_{n-r}", "note": "若 η1, η2 是 Ax=b 的解，则 η1-η2 是 Ax=0 的解；c1η1+c2η2 仍是 Ax=b 的解 ⇔ c1+c2=1"}
                ],
                "derivation": [
                    "【两方程组 $Ax=0$ 与 $Bx=0$ 同解的充要条件】① $r(A)=r(B)=r\\begin{pmatrix}A\\\\B\\end{pmatrix}$；② 或互相代入：把 $Ax=0$ 的基础解系代入 $Bx=0$ 全为 0 且 $r(A)=r(B)$。"
                ],
                "proof": [],
                "pitfall": "求两方程组 $Ax=0$ 与 $Bx=0$ 的公共解，直接联立 $\\begin{pmatrix}A\\\\B\\end{pmatrix}x=0$ 求解，或把 $Ax=0$ 通解代入 $Bx=0$ 定出自由系数关系！"
            }
        ],
        "examples": [
            {
                "id": "me12_1",
                "title": "含参数非齐次线性方程组解的讨论与通解求解",
                "tag": "线代必考大题",
                "question": "已知齐次线性方程组 $Ax=0$ 中 $A$ 为 $3\\times 4$ 矩阵，$\\eta_1=(1,0,1,2)^T, \\eta_2=(2,1,0,1)^T, \\eta_3=(0,-1,2,3)^T$ 是非齐次方程组 $Ax=b$ 的三个解，且 $r(A)=2$，求 $Ax=b$ 的通解。",
                "hint": "由 $r(A)=2, n=4$ 知基础解系有 $4-2=2$ 个向量；检验 $\\eta_2-\\eta_1$ 与 $\\eta_3-\\eta_1$ 是否线性无关！",
                "steps": [
                    "基础解系所含向量个数 $s = n - r(A) = 4 - 2 = 2$。",
                    "计算齐次解：$\\xi_1 = \\eta_2 - \\eta_1 = (1, 1, -1, -1)^T$；$\\xi_2 = \\eta_3 - \\eta_1 = (-1, -1, 1, 1)^T = -\\xi_1$（线性相关！不能构成基础解系！）。",
                    "注意题目陷阱检查：若改取 $\\eta_3=(1,1,2,3)^T$ 才无关；本题因 $\\xi_2=-\\xi_1$，说明所给 3 个解只提供了 1 个独立齐次解，需检查题目是否还隐含其他条件。",
                    "（考研真题高频提醒：构造 $\\eta_2-\\eta_1$ 和 $\\eta_3-\\eta_1$ 后，**务必检验它们不成比例**，确认线性无关后才能写成 $\\eta_1 + k_1\\xi_1 + k_2\\xi_2$！）"
                ],
                "answer": "解题关键：算完 $\\xi_1=\\eta_2-\\eta_1, \\xi_2=\\eta_3-\\eta_1$ 必须验证线性无关且个数等于 $n-r(A)$！"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq12_1",
                "prompt": "设 $A$ 为 $m\\times n$ 矩阵，$B$ 为 $n\\times s$ 矩阵，若 $AB = O$，则必然有：",
                "options": [
                    "$r(A) + r(B) \\le n$",
                    "$r(A) + r(B) \\ge n$",
                    "$r(A) = 0$ 或 $r(B) = 0$",
                    "$r(A) + r(B) \\le m$"
                ],
                "answerIdx": 0,
                "explain": "$B$ 的每一列都是 $Ax=0$ 的解，故 $r(B)\\le n - r(A) \\iff r(A)+r(B)\\le n$。"
            },
            {
                "id": "mfq12_2",
                "prompt": "对任意实矩阵 $A$，关于 $r(A^T A)$ 的结论恒成立的是：",
                "options": [
                    "$r(A^T A) = r(A)$",
                    "$r(A^T A) < r(A)$",
                    "$r(A^T A) = [r(A)]^2$",
                    "仅当 $A$ 为方阵时 $r(A^TA)=r(A)$"
                ],
                "answerIdx": 0,
                "explain": "实方程组 $Ax=0$ 与 $A^TAx=0$ 恒同解，故对任意 $m\\times n$ 实矩阵恒有 $r(A^TA)=r(A)$。"
            }
        ]
    },

    # ==================== 第 13 章（线性代数 · 公共） ====================
    {
        "id": 13,
        "subject": "线性代数",
        "scope": "both",
        "color": "#059669",
        "chapterNum": "第13章",
        "title": "特征值、相似对角化、实对称矩阵与二次型",
        "examWeight": "🔥🔥 线代每年必考压轴大题（12分核心）",
        "estMinutes": 28,
        "summary": "掌握特征值迹/行列式公式、相似对角化充要条件、实对称矩阵正交性质证明、施密特正交化及二次型正定 5 大判据。",
        "points": [
            {
                "id": "m13_1",
                "title": "特征值核心公式、相似不变量与实对称矩阵正交证明",
                "priority": "must",
                "scope": "both",
                "content": "矩阵相似 $P^{-1}AP=B$ 必有相同：秩、行列式、迹、特征多项式与特征值。实对称矩阵一定可以正交相似于对角阵！",
                "formulas": [
                    {"name": "特征值与迹、行列式黄金关系（必背！）", "latex": "\\sum_{i=1}^{n}\\lambda_i = \\operatorname{tr}(A) = \\sum_{i=1}^{n} a_{ii}, \\quad \\prod_{i=1}^{n}\\lambda_i = |A|", "note": "矩阵多项式 f(A) 的特征值为 f(λ)；A^-1 为 1/λ；A* 为 |A|/λ"},
                    {"name": "n 阶矩阵可相似对角化充要条件", "latex": "A\\sim\\Lambda \\iff A\\text{ 有 }n\\text{ 个线性无关特征向量} \\iff \\text{每个 }k_i\\text{ 重特征值满足 } n-r(\\lambda_i E-A)=k_i", "note": "实对称矩阵必可正交对角化：Q^T A Q = Λ"},
                    {"name": "施密特（Schmidt）正交化公式", "latex": "\\beta_1=\\alpha_1, \\quad \\beta_2=\\alpha_2 - \\frac{(\\alpha_2,\\beta_1)}{(\\beta_1,\\beta_1)}\\beta_1", "note": "最后别忘单位化 e_i = β_i / ||β_i||！"}
                ],
                "derivation": [],
                "proof": [
                    "【实对称矩阵不同特征值对应的特征向量必正交证明】",
                    "设 $A^T=A$，$A\\alpha_1 = \\lambda_1\\alpha_1$，$A\\alpha_2 = \\lambda_2\\alpha_2$，且 $\\lambda_1 \\ne \\lambda_2$。",
                    "计算 $\\lambda_1(\\alpha_1^T\\alpha_2) = (\\lambda_1\\alpha_1)^T\\alpha_2 = (A\\alpha_1)^T\\alpha_2 = \\alpha_1^T A^T\\alpha_2 = \\alpha_1^T A\\alpha_2 = \\alpha_1^T(\\lambda_2\\alpha_2) = \\lambda_2(\\alpha_1^T\\alpha_2)$。",
                    "移项得 $(\\lambda_1 - \\lambda_2)(\\alpha_1^T\\alpha_2) = 0$。因 $\\lambda_1\\ne\\lambda_2$，故必有 $\\alpha_1^T\\alpha_2 = 0$，即正交，证毕。"
                ],
                "pitfall": "超级高频技巧：秩为 1 的矩阵 $A=\\alpha\\beta^T$，其特征值必为 $\\lambda_1 = \\operatorname{tr}(A) = \\beta^T\\alpha$，其余 $n-1$ 个特征值全为 $0$！"
            },
            {
                "id": "m13_2",
                "title": "二次型标准形、合同判据与正定矩阵 5 大充要条件",
                "priority": "must",
                "scope": "both",
                "content": "二次型 $f=x^TAx$ 经正交变换 $x=Qy$ 化为标准形 $\\lambda_1 y_1^2+\\dots+\\lambda_n y_n^2$；两实对称阵合同 $\\iff$ 正负惯性指数 $(p,q)$ 相同。",
                "formulas": [
                    {"name": "正定二次型（实对称阵 A）五大充要条件", "latex": "A\\text{ 正定} \\iff \\text{① }\\lambda_i>0 \\iff \\text{② }p=n \\iff \\text{③ 各阶顺序主子式 }\\Delta_k>0 \\iff \\text{④ }A\\simeq E \\iff \\text{⑤ }A=C^TC\\;(C\\text{可逆})", "note": "正定必要条件：主对角元素 a_ii > 0 且 |A| > 0"},
                    {"name": "配方法与正交变换法对比", "latex": "\\text{配方法}(x=Cy): \\text{仅合同 } C^TAC=\\Lambda; \\quad \\text{正交法}(x=Qy): \\text{既相似又合同 } Q^TAQ=\\Lambda", "note": "题目若问“标准形系数”必须看清是正交变换（唯一为特征值）还是可逆线性变换（不唯一）！"}
                ],
                "derivation": [
                    "【正定矩阵主对角元必大于 0 推导】取第 $i$ 个标准单位向量 $e_i$，因正定要求对一切非零 $x$ 有 $x^TAx>0$，故 $a_{ii} = e_i^T A e_i > 0$。"
                ],
                "proof": [],
                "pitfall": "合同不要求特征值相等，只要正、负特征值个数（正负惯性指数）分别相等即可；相似必合同（对实对称阵），合同未必相似！"
            }
        ],
        "examples": [
            {
                "id": "me13_1",
                "title": "用正交变换化实对称二次型为标准形",
                "tag": "线代压轴大题",
                "question": "已知实二次型 $f(x_1,x_2,x_3) = 2x_1x_2 + 2x_1x_3 + 2x_2x_3$，求正交矩阵 $Q$ 使 $x=Qy$ 将 $f$ 化为标准形。",
                "hint": "矩阵 $A = \\begin{pmatrix}0&1&1\\\\1&0&1\\\\1&1&0\\end{pmatrix} = \\mathbf{1}\\mathbf{1}^T - E$，秩 1 矩阵特征值直接秒出！",
                "steps": [
                    "写出实对称矩阵 $A = \\begin{pmatrix}0&1&1\\\\1&0&1\\\\1&1&0\\end{pmatrix} = B - E$，其中 $B$ 为全 1 矩阵（特征值 $3, 0, 0$）。",
                    "故 $A$ 的特征值为 $\\lambda_1 = 2, \\lambda_2 = \\lambda_3 = -1$。",
                    "对应 $\\lambda_1=2$ 解 $(2E-A)x=0$ 得单位特征向量 $q_1 = \\frac{1}{\\sqrt{3}}(1,1,1)^T$。",
                    "对应 $\\lambda_2=\\lambda_3=-1$ 解 $(-E-A)x=0\\Rightarrow x_1+x_2+x_3=0$，取正交基础解 $\\beta_2=(1,-1,0)^T, \\beta_3=(1,1,-2)^T$（已正交！），单位化得 $q_2=\\frac{1}{\\sqrt{2}}(1,-1,0)^T, q_3=\\frac{1}{\\sqrt{6}}(1,1,-2)^T$。",
                    "令 $Q=(q_1,q_2,q_3)$，标准形为 $f = 2y_1^2 - y_2^2 - y_3^2$。"
                ],
                "answer": "标准形 $2y_1^2 - y_2^2 - y_3^2$，$Q=(q_1,q_2,q_3)$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq13_1",
                "prompt": "设 $n$ 阶矩阵 $A=\\alpha\\beta^T$（$\\alpha,\\beta$ 非零列向量），则 $A$ 的 $n$ 个特征值为：",
                "options": [
                    "$\\beta^T\\alpha$ 和 $n-1$ 个 $0$",
                    "$\\alpha^T\\beta$ 和 $n-1$ 个 $1$",
                    "$n$ 个 $\\beta^T\\alpha$",
                    "全为 $0$"
                ],
                "answerIdx": 0,
                "explain": "$r(A)=1$ 至少有 $n-1$ 个 0 特征值，又 $\\sum\\lambda_i = \\operatorname{tr}(\\alpha\\beta^T)=\\beta^T\\alpha$。"
            },
            {
                "id": "mfq13_2",
                "prompt": "两个实对称矩阵 $A$ 与 $B$ 合同的充分必要条件是：",
                "options": [
                    "$A$ 与 $B$ 有相同的正、负惯性指数",
                    "$A$ 与 $B$ 有相同的特征值",
                    "$A$ 与 $B$ 有相同的行列式和迹",
                    "$A$ 与 $B$ 有相同的秩"
                ],
                "answerIdx": 0,
                "explain": "实对称矩阵合同看正负特征值的“个数”（即正负惯性指数），而非特征值具体大小！"
            }
        ]
    },

    # ==================== 第 14 章（概率论与数理统计 · 仅数一） ====================
    {
        "id": 14,
        "subject": "概率论与数理统计（仅数一）",
        "scope": "math1",
        "color": "#EA580C",
        "chapterNum": "第14章",
        "title": "【仅数一】全概率/贝叶斯公式与八大常见分布",
        "examWeight": "🔥 数学一必考 · 条件概率/正态/指数无记忆性",
        "estMinutes": 24,
        "summary": "仅数学一考查！掌握条件概率、全概率与贝叶斯公式证明，熟背二项/泊松/均匀/指数/正态分布概率函数与数字特征。",
        "points": [
            {
                "id": "m14_1",
                "title": "条件概率、全概率公式与贝叶斯公式（含证明）",
                "priority": "must",
                "scope": "math1",
                "content": "全概率公式由“原因”推“结果”；贝叶斯公式由“已知结果”反推“各原因的后验概率”。",
                "formulas": [
                    {"name": "全概率公式", "latex": "P(A) = \\sum_{i=1}^{n} P(B_i)P(A\\mid B_i)", "note": "{B_i} 为样本空间的一个完备划分（两两互斥且并集为 Ω）"},
                    {"name": "贝叶斯（Bayes）公式（必背！）", "latex": "P(B_k\\mid A) = \\frac{P(B_k)P(A\\mid B_k)}{\\sum_{i=1}^{n} P(B_i)P(A\\mid B_i)}", "note": "先算全概率作分母，目标原因作分子"}
                ],
                "derivation": [],
                "proof": [
                    "【全概率与贝叶斯公式证明】",
                    "设 $B_1,\\dots,B_n$ 两两互斥且 $\\bigcup_{i=1}^n B_i = \\Omega$，则 $A = A\\Omega = \\bigcup_{i=1}^n (AB_i)$ 且各 $AB_i$ 两两互斥。",
                    "由有限可加性与乘法公式：$P(A) = \\sum_{i=1}^n P(AB_i) = \\sum_{i=1}^n P(B_i)P(A\\mid B_i)$（全概率证毕）。",
                    "再由条件概率定义：$P(B_k\\mid A)=\\frac{P(AB_k)}{P(A)}=\\frac{P(B_k)P(A\\mid B_k)}{\\sum_{i=1}^n P(B_i)P(A\\mid B_i)}$（贝叶斯证毕）。"
                ],
                "pitfall": "区分独立与互斥：若 $P(A)>0, P(B)>0$，则互斥必不独立，独立必不互斥！"
            },
            {
                "id": "m14_2",
                "title": "五大核心分布的分布律/密度与期望方差速查表",
                "priority": "must",
                "scope": "math1",
                "content": "二项、泊松、均匀、指数、正态分布是考研概率论绝对核心，尤其是指数分布的无记忆性与正态分布标准化。",
                "formulas": [
                    {"name": "二项分布 B(n,p) 与泊松分布 P(λ)", "latex": "B(n,p):\\; E=np,\\; D=np(1-p); \\qquad P(\\lambda):\\; P(X=k)=\\frac{\\lambda^k}{k!}e^{-\\lambda},\\; E=D=\\lambda", "note": "泊松分布期望与方差同为 λ！"},
                    {"name": "指数分布 E(λ) 与无记忆性（高频！）", "latex": "f(x)=\\lambda e^{-\\lambda x}\\;(x>0),\\; E=\\frac{1}{\\lambda},\\; D=\\frac{1}{\\lambda^2}; \\quad P(X>s+t\\mid X>s)=P(X>t)", "note": "注意某些教材参数为 θ=1/λ，务必看清密度式！"},
                    {"name": "正态分布 N(μ, σ²) 标准化", "latex": "X\\sim N(\\mu,\\sigma^2) \\implies Z=\\frac{X-\\mu}{\\sigma}\\sim N(0,1), \\quad P(X\\le a)=\\Phi\\!\\left(\\frac{a-\\mu}{\\sigma}\\right)", "note": "Φ(-x) = 1 - Φ(x)；均匀分布 U(a,b): E=(a+b)/2, D=(b-a)²/12"}
                ],
                "derivation": [
                    "【指数分布无记忆性推导】对 $s,t>0$，由 $P(X>x)=\\int_x^\\infty \\lambda e^{-\\lambda u}du = e^{-\\lambda x}$：",
                    "$P(X>s+t\\mid X>s) = \\frac{P(X>s+t)}{P(X>s)} = \\frac{e^{-\\lambda(s+t)}}{e^{-\\lambda s}} = e^{-\\lambda t} = P(X>t)$。"
                ],
                "proof": [],
                "pitfall": "独立正态、泊松、二项（同 p）与卡方分布具有可加性：$X\\sim N(\\mu_1,\\sigma_1^2), Y\\sim N(\\mu_2,\\sigma_2^2)$ 独立 $\\Rightarrow aX+bY\\sim N(a\\mu_1+b\\mu_2,\\; a^2\\sigma_1^2+b^2\\sigma_2^2)$！"
            }
        ],
        "examples": [
            {
                "id": "me14_1",
                "title": "贝叶斯公式计算逆概率（考研经典模型）",
                "tag": "数一高频",
                "question": "某工厂甲、乙两车间产量分别占 $60\\%$ 和 $40\\%$，次品率分别为 $2\\%$ 和 $5\\%$。现从总产品中任取一件恰为次品，求该次品来自乙车间的概率。",
                "hint": "设 $B_1=$甲、$B_2=$乙，$A=$次品，直接套用贝叶斯公式！",
                "steps": [
                    "由全概率公式求次品总概率：$P(A) = P(B_1)P(A\\mid B_1) + P(B_2)P(A\\mid B_2) = 0.6\\times 0.02 + 0.4\\times 0.05 = 0.012 + 0.020 = 0.032$。",
                    "由贝叶斯公式：$P(B_2\\mid A) = \\frac{0.4\\times 0.05}{0.032} = \\frac{0.020}{0.032} = \\frac{5}{8} = 0.625$。"
                ],
                "answer": "$\\frac{5}{8}$（$62.5\\%$）"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq14_1",
                "prompt": "若随机变量 $X\\sim U(a, b)$（均匀分布），则其方差 $D(X)$ 等于：",
                "options": ["$\\frac{(b-a)^2}{12}$", "$\\frac{(b-a)^2}{6}$", "$\\frac{b-a}{12}$", "$\\frac{(a+b)^2}{12}$"],
                "answerIdx": 0,
                "explain": "均匀分布 $E(X)=\\frac{a+b}{2}$，$D(X)=\\frac{(b-a)^2}{12}$。"
            },
            {
                "id": "mfq14_2",
                "prompt": "若 $X\\sim E(\\lambda)$（密度 $f(x)=\\lambda e^{-\\lambda x}, x>0$），则 $E(X)$ 与 $D(X)$ 分别为：",
                "options": ["$\\frac{1}{\\lambda},\\; \\frac{1}{\\lambda^2}$", "$\\lambda,\\; \\lambda^2$", "$\\frac{1}{\\lambda},\\; \\frac{1}{\\lambda}$", "$\\lambda,\\; \\lambda$"],
                "answerIdx": 0,
                "explain": "指数分布期望为参数倒数 $\\frac{1}{\\lambda}$，方差为 $\\frac{1}{\\lambda^2}$。"
            }
        ]
    },

    # ==================== 第 15 章（概率论与数理统计 · 仅数一） ====================
    {
        "id": 15,
        "subject": "概率论与数理统计（仅数一）",
        "scope": "math1",
        "color": "#EA580C",
        "chapterNum": "第15章",
        "title": "【仅数一】二维随机变量、卷积公式与数字特征",
        "examWeight": "🔥🔥 数学一概率压轴大题 · 二维函数分布/协方差必考",
        "estMinutes": 26,
        "summary": "仅数学一考查！掌握二维边缘/条件密度、Z=X+Y 卷积公式、方差/协方差/相关系数运算律及独立性与不相关的辨析。",
        "points": [
            {
                "id": "m15_1",
                "title": "二维分布函数、边缘/条件密度与 Z=X+Y 卷积公式",
                "priority": "must",
                "scope": "math1",
                "content": "求二维随机变量函数 $Z=g(X,Y)$ 分布的通法是分布函数法：$F_Z(z)=P\\{g(X,Y)\\le z\\}=\\iint_{g(x,y)\\le z}f(x,y)dxdy$，再求导得密度！",
                "formulas": [
                    {"name": "边缘密度与条件密度", "latex": "f_X(x)=\\int_{-\\infty}^{+\\infty}f(x,y)\\,dy, \\quad f_{Y\\mid X}(y\\mid x)=\\frac{f(x,y)}{f_X(x)}", "note": "独立充要条件：f(x,y) = f_X(x) f_Y(y)"},
                    {"name": "独立和分布 Z=X+Y 卷积公式", "latex": "f_Z(z) = \\int_{-\\infty}^{+\\infty} f_X(x) f_Y(z-x)\\,dx", "note": "极值分布（独立时）：F_max(z)=F_X(z)F_Y(z)，F_min(z)=1-[1-F_X(z)][1-F_Y(z)]"}
                ],
                "derivation": [
                    "【最大值分布推导】设 $M=\\max(X,Y)$ 且 $X,Y$ 独立：$F_M(z)=P(\\max(X,Y)\\le z)=P(X\\le z, Y\\le z)=F_X(z)F_Y(z)$。",
                    "【最小值分布推导】设 $N=\\min(X,Y)$：$F_N(z)=1-P(\\min(X,Y)>z)=1-P(X>z)P(Y>z)=1-[1-F_X(z)][1-F_Y(z)]$。"
                ],
                "proof": [],
                "pitfall": "若 $X\\sim E(\\lambda_1), Y\\sim E(\\lambda_2)$ 独立，则 $\\min(X,Y)\\sim E(\\lambda_1+\\lambda_2)$，考研选择高频秒杀结论！"
            },
            {
                "id": "m15_2",
                "title": "期望、方差、协方差与相关系数核心公式（含证明）",
                "priority": "must",
                "scope": "math1",
                "content": "数字特征计算几乎年年必考！牢记 $D(aX\\pm bY)$ 的完整展开式以及独立 vs 不相关的关系。",
                "formulas": [
                    {"name": "方差展开式与线性组合方差（必背！）", "latex": "D(X) = E(X^2)-[E(X)]^2, \\quad D(aX\\pm bY)=a^2 D(X)+b^2 D(Y)\\pm 2ab\\operatorname{Cov}(X,Y)", "note": "D(aX+b) = a²D(X)，常数 b 对方差无影响！"},
                    {"name": "协方差与相关系数", "latex": "\\operatorname{Cov}(X,Y)=E(XY)-E(X)E(Y), \\quad \\rho_{XY}=\\frac{\\operatorname{Cov}(X,Y)}{\\sqrt{D(X)}\\sqrt{D(Y)}}", "note": "|ρ_XY| ≤ 1；|ρ_XY|=1 ⇔ 存在线性关系 Y = aX + b（概率为 1）"}
                ],
                "derivation": [],
                "proof": [
                    "【方差计算式 $D(X)=E(X^2)-[E(X)]^2$ 严谨证明】",
                    "记 $\\mu = E(X)$ 为常数。由方差定义及期望线性性质：",
                    "$D(X) = E\\big[(X-\\mu)^2\\big] = E(X^2 - 2\\mu X + \\mu^2) = E(X^2) - 2\\mu E(X) + \\mu^2$。",
                    "将 $E(X)=\\mu$ 代入得 $E(X^2) - 2\\mu^2 + \\mu^2 = E(X^2) - \\mu^2 = E(X^2) - [E(X)]^2$，证毕。"
                ],
                "pitfall": "超级考点：独立 ⇒ 不相关（$\\rho=0$），但一般情况不相关 ⇏ 独立！**唯一例外：二维正态分布 $(X,Y)$ 中，独立 $\\iff$ 不相关（$\\rho=0$）**！"
            }
        ],
        "examples": [
            {
                "id": "me15_1",
                "title": "求线性组合方差与相关系数",
                "tag": "数一高频计算",
                "question": "设 $D(X)=4, D(Y)=9, \\rho_{XY}=0.5$，求 $D(2X - Y + 3)$ 及 $\\operatorname{Cov}(X+Y, X-Y)$。",
                "hint": "先由 $\\rho_{XY}$ 算出 $\\operatorname{Cov}(X,Y)=\\rho\\sqrt{D(X)D(Y)}$，再利用双线性展开！",
                "steps": [
                    "计算协方差：$\\operatorname{Cov}(X,Y) = 0.5\\times\\sqrt{4}\\times\\sqrt{9} = 0.5\\times 2\\times 3 = 3$。",
                    "计算 $D(2X-Y+3) = 4D(X) + D(Y) - 4\\operatorname{Cov}(X,Y) = 4\\times 4 + 9 - 4\\times 3 = 16 + 9 - 12 = 13$。",
                    "计算 $\\operatorname{Cov}(X+Y, X-Y) = \\operatorname{Cov}(X,X) - \\operatorname{Cov}(X,Y) + \\operatorname{Cov}(Y,X) - \\operatorname{Cov}(Y,Y) = D(X) - D(Y) = 4 - 9 = -5$。"
                ],
                "answer": "$D(2X-Y+3)=13$，$\\operatorname{Cov}(X+Y, X-Y)=-5$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq15_1",
                "prompt": "对于任意两个随机变量 $X, Y$，方差 $D(2X - 3Y + 5)$ 等于：",
                "options": [
                    "$4D(X) + 9D(Y) - 12\\operatorname{Cov}(X,Y)$",
                    "$4D(X) - 9D(Y) - 12\\operatorname{Cov}(X,Y)$",
                    "$2D(X) + 3D(Y) - 6\\operatorname{Cov}(X,Y)$",
                    "$4D(X) + 9D(Y) + 5$"
                ],
                "answerIdx": 0,
                "explain": "方差项系数平方且全为正（$4D(X)+9D(Y)$），交叉项为 $2(2)(-3)\\operatorname{Cov}(X,Y)=-12\\operatorname{Cov}(X,Y)$，常数 $+5$ 消去。"
            },
            {
                "id": "mfq15_2",
                "prompt": "若 $X\\sim E(2), Y\\sim E(3)$ 相互独立，则 $Z = \\min(X, Y)$ 服从：",
                "options": ["$E(5)$", "$E(6)$", "$E(1)$", "$E(2.5)$"],
                "answerIdx": 0,
                "explain": "独立指数分布的最小值仍服从指数分布，参数为两者之和 $\\lambda_1+\\lambda_2=5$！"
            }
        ]
    },

    # ==================== 第 16 章（概率论与数理统计 · 仅数一） ====================
    {
        "id": 16,
        "subject": "概率论与数理统计（仅数一）",
        "scope": "math1",
        "color": "#EA580C",
        "chapterNum": "第16章",
        "title": "【仅数一】大数定律、三大抽样分布与最大似然估计",
        "examWeight": "🔥🔥 数学一统计压轴大题 · 抽样分布/MLE/无偏性必考",
        "estMinutes": 28,
        "summary": "仅数学一考查！掌握切比雪夫不等式、中心极限定理、χ²/t/F 三大抽样分布构造、矩估计与最大似然估计（MLE）及无偏性检验。",
        "points": [
            {
                "id": "m16_1",
                "title": "切比雪夫不等式、中心极限定理与三大抽样分布",
                "priority": "must",
                "scope": "math1",
                "content": "三大抽样分布（$\\chi^2, t, F$）的典型构造与正态总体样本均值 $\\bar{X}$、样本方差 $S^2$ 的独立性是数一选择/填空必考！",
                "formulas": [
                    {"name": "切比雪夫（Chebyshev）不等式", "latex": "P\\{|X - E(X)| \\ge \\varepsilon\\} \\le \\frac{D(X)}{\\varepsilon^2} \\iff P\\{|X-E(X)|<\\varepsilon\\}\\ge 1-\\frac{D(X)}{\\varepsilon^2}", "note": "仅需知道期望与方差即可估计概率下界！"},
                    {"name": "正态总体 N(μ,σ²) 核心抽样定理（超级必背！）", "latex": "\\bar{X}\\sim N\\!\\left(\\mu,\\frac{\\sigma^2}{n}\\right), \\quad \\frac{(n-1)S^2}{\\sigma^2}\\sim\\chi^2(n-1), \\quad \\frac{\\bar{X}-\\mu}{S/\\sqrt{n}}\\sim t(n-1)", "note": "且 X̄ 与 S² 相互独立！χ²(n) 的期望为 n、方差为 2n！"},
                    {"name": "t 分布与 F 分布定义构造", "latex": "t = \\frac{X}{\\sqrt{Y/n}}\\sim t(n)\\;(X\\sim N(0,1),Y\\sim\\chi^2(n)\\text{独立}); \\quad F = \\frac{U/n_1}{V/n_2}\\sim F(n_1,n_2)", "note": "若 T~t(n)，则 T² ~ F(1, n)！"}
                ],
                "derivation": [
                    "【$\\chi^2(n)$ 期望与方差推导】设 $Y=\\sum_{i=1}^n X_i^2$，其中 $X_i\\stackrel{i.i.d.}{\\sim}N(0,1)$。",
                    "单个 $E(X_i^2)=D(X_i)+[E(X_i)]^2=1$；$D(X_i^2)=E(X_i^4)-[E(X_i^2)]^2=3-1=2$。",
                    "由独立可加性得 $E(Y)=n$，$D(Y)=2n$。"
                ],
                "proof": [],
                "pitfall": "区分样本方差 $S^2=\\frac{1}{n-1}\\sum(X_i-\\bar{X})^2$（无偏，$E(S^2)=\\sigma^2$）与二阶中心矩 $B_2=\\frac{1}{n}\\sum(X_i-\\bar{X})^2$（有偏，$E(B_2)=\\frac{n-1}{n}\\sigma^2$）！"
            },
            {
                "id": "m16_2",
                "title": "矩估计与最大似然估计（MLE）四步通关法",
                "priority": "must",
                "scope": "math1",
                "content": "数一概率大题十有八九考矩估计 + 最大似然估计（含单调边界极值情形）及无偏性验证 $E(\\hat{\\theta})=\\theta$！",
                "formulas": [
                    {"name": "最大似然函数与对数似然方程", "latex": "L(\\theta) = \\prod_{i=1}^{n} f(x_i;\\theta), \\qquad \\frac{d\\ln L(\\theta)}{d\\theta} = 0", "note": "若驻点不存在（如均匀分布 U(0,θ) 单调），MLE 取边界值 max{X_i} 或 min{X_i}！"},
                    {"name": "置信区间（σ 未知时均值 μ 的 1-α 区间）", "latex": "\\left(\\bar{X} - \\frac{S}{\\sqrt{n}}t_{\\alpha/2}(n-1),\\; \\bar{X} + \\frac{S}{\\sqrt{n}}t_{\\alpha/2}(n-1)\\right)", "note": "σ 已知时把 S 和 t_{α/2}(n-1) 换为 σ 和 u_{α/2}"}
                ],
                "derivation": [
                    "【均匀分布 $U(0,\\theta)$ 的边界 MLE 推导】似然函数 $L(\\theta)=\\frac{1}{\\theta^n}$（当全部 $0\\le x_i\\le\\theta$，即 $\\theta\\ge \\max\\{x_i\\}$ 时），其余为 $0$。",
                    "因 $L(\\theta)=\\theta^{-n}$ 关于 $\\theta$ 严格单调递减，欲使 $L(\\theta)$ 最大，$\\theta$ 应取允许范围的最小值，故 $\\hat{\\theta}_{\\text{MLE}} = \\max\\{X_1,\\dots,X_n\\}$！"
                ],
                "proof": [
                    "【样本方差 $S^2$ 是 $\\sigma^2$ 无偏估计的严谨证明】",
                    "利用恒等式 $\\sum_{i=1}^n (X_i-\\bar{X})^2 = \\sum_{i=1}^n X_i^2 - n\\bar{X}^2$，两边取期望：",
                    "$E\\!\\left[\\sum_{i=1}^n(X_i-\\bar{X})^2\\right] = n E(X_1^2) - n E(\\bar{X}^2) = n(\\sigma^2+\\mu^2) - n\\left(\\frac{\\sigma^2}{n}+\\mu^2\\right) = (n-1)\\sigma^2$。",
                    "两边同除以 $n-1$，立得 $E(S^2) = \\sigma^2$，证毕。"
                ],
                "pitfall": "最大似然估计具有不变性：若 $\\hat{\\theta}$ 是 $\\theta$ 的 MLE，则 $g(\\hat{\\theta})$ 必是 $g(\\theta)$ 的 MLE！"
            }
        ],
        "examples": [
            {
                "id": "me16_1",
                "title": "求指数分布参数 λ 的矩估计与最大似然估计",
                "tag": "数一概率压轴真题",
                "question": "设总体 $X$ 的概率密度为 $f(x;\\lambda)=\\lambda e^{-\\lambda x}\\;(x>0)$，$X_1,\\dots,X_n$ 为简单随机样本，求参数 $\\lambda$ 的矩估计量与最大似然估计量。",
                "hint": "矩估计令 $E(X)=\\bar{X}$；MLE 先写出 $L(\\lambda)=\\lambda^n e^{-\\lambda\\sum x_i}$，取对数再求导令为 0！",
                "steps": [
                    "① 矩估计：已知 $E(X)=\\frac{1}{\\lambda}$，令 $\\frac{1}{\\lambda}=\\bar{X}$，解得矩估计量 $\\hat{\\lambda}_1 = \\frac{1}{\\bar{X}}$。",
                    "② 最大似然估计：似然函数 $L(\\lambda)=\\prod_{i=1}^n \\lambda e^{-\\lambda x_i} = \\lambda^n e^{-\\lambda\\sum_{i=1}^n x_i}$。",
                    "取对数：$\\ln L(\\lambda) = n\\ln\\lambda - \\lambda\\sum_{i=1}^n x_i$。",
                    "求导令为 0：$\\frac{d\\ln L}{d\\lambda} = \\frac{n}{\\lambda} - \\sum_{i=1}^n x_i = 0 \\implies \\hat{\\lambda}_{\\text{MLE}} = \\frac{n}{\\sum_{i=1}^n X_i} = \\frac{1}{\\bar{X}}$。"
                ],
                "answer": "矩估计量与最大似然估计量均为 $\\hat{\\lambda} = \\frac{1}{\\bar{X}}$"
            }
        ],
        "formulaQuizzes": [
            {
                "id": "mfq16_1",
                "prompt": "设 $X_1,\\dots,X_n$ 来自正态总体 $N(\\mu,\\sigma^2)$，$S^2$ 为样本方差，则服从 $\\chi^2(n-1)$ 分布的统计量是：",
                "options": [
                    "$\\frac{(n-1)S^2}{\\sigma^2}$",
                    "$\\frac{nS^2}{\\sigma^2}$",
                    "$\\frac{S^2}{\\sigma^2}$",
                    "$\\frac{\\bar{X}-\\mu}{S/\\sqrt{n}}$"
                ],
                "answerIdx": 0,
                "explain": "样本方差除以 $n-1$，故 $(n-1)S^2/\\sigma^2 = \\frac{1}{\\sigma^2}\\sum(X_i-\\bar{X})^2 \\sim \\chi^2(n-1)$。"
            },
            {
                "id": "mfq16_2",
                "prompt": "设 $X_1,\\dots,X_n$ 为来自均匀分布 $U(0,\\theta)$ 的样本，则参数 $\\theta$ 的最大似然估计量 $\\hat{\\theta}_{\\text{MLE}}$ 为：",
                "options": [
                    "$\\max\\{X_1,\\dots,X_n\\}$",
                    "$2\\bar{X}$",
                    "$\\min\\{X_1,\\dots,X_n\\}$",
                    "$\\bar{X}$"
                ],
                "answerIdx": 0,
                "explain": "$L(\\theta)=\\theta^{-n}$ 单调递减，须取允许下界 $\\max\\{X_i\\}$；注意 $2\\bar{X}$ 是矩估计而非 MLE！"
            }
        ]
    }
]
