/**
 * 研数通 - 考研数学（数学一 / 数学二一键切换）主控制器
 */
(function () {
  const $ = (id) => document.getElementById(id);

  let data = null;
  let allChapters = [];
  let chapterById = {};
  let state = null;
  let todayStr = MathCurve.formatLocalDate();

  let chSession = null;
  let fqSession = null;

  let hbTab = "formulas"; // formulas | proofs | examples | points | wrong
  let hbQuery = "";
  let hbMask = false;
  let chSubjectFilter = "all"; // all | 高数 | 线代 | 概率

  let calYear = new Date().getFullYear();
  let calMonth = new Date().getMonth();

  function esc(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  let toastTimer = null;
  function showToast(msg) {
    const el = $("toast");
    el.textContent = msg;
    el.classList.remove("hidden");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.add("hidden"), 2300);
  }

  function getActiveChapters() {
    return MathCurve.filterChaptersByExam(allChapters, state.examType);
  }

  function getExamLabel() {
    return state.examType === "math2" ? "数学二" : "数学一";
  }

  function matchSubjectKey(ch, key) {
    if (key === "all") return true;
    if (key === "高数") return ch.subject.includes("高等数学");
    if (key === "线代") return ch.subject.includes("线性代数");
    if (key === "概率") return ch.subject.includes("概率");
    return true;
  }

  function renderFormulaCard(f, masked = false, extraRef = "") {
    return `
      <div class="formula-box">
        <div class="fb-head">
          <span class="fb-name">📐 ${esc(f.name)}</span>
          ${extraRef ? `<span class="ch-est">${esc(extraRef)}</span>` : ""}
        </div>
        <div class="fb-math ${masked ? "masked" : ""}" data-toggle-mask="1" title="点击显示/遮挡公式">
          ${MathRender.renderLatexBlock(f.latex)}
        </div>
        ${masked ? `<div class="fb-mask-tip">👆 点击上方模糊区核对公式</div>` : ""}
        ${f.note ? `<div class="fb-note">💡 ${MathRender.renderMixedText(f.note)}</div>` : ""}
      </div>
    `;
  }

  function renderPointCard(p, maskFormulas = false, showRateBar = true, chapterRef = "") {
    const rating = state.pointMastery[p.id] || "";
    const formulasHtml = (p.formulas || []).map((f) => renderFormulaCard(f, maskFormulas)).join("");
    const derivHtml =
      p.derivation && p.derivation.length
        ? `
          <details class="details-box details-derivation">
            <summary>📐 公式推导过程（${p.derivation.length} 步）</summary>
            <div class="details-body">
              ${p.derivation.map((l) => `<div class="step-line">${MathRender.renderMixedText(l)}</div>`).join("")}
            </div>
          </details>
        `
        : "";
    const proofHtml =
      p.proof && p.proof.length
        ? `
          <details class="details-box details-proof">
            <summary>🏛️ 重要结论严谨证明（${p.proof.length} 步）</summary>
            <div class="details-body">
              ${p.proof.map((l) => `<div class="step-line">${MathRender.renderMixedText(l)}</div>`).join("")}
            </div>
          </details>
        `
        : "";
    const pitfallHtml = p.pitfall
      ? `<div class="pitfall-box"><strong>⚠️ 考研避坑：</strong>${MathRender.renderMixedText(p.pitfall)}</div>`
      : "";
    const rateHtml = showRateBar
      ? `
        <div class="rate-bar">
          <button class="rate-btn ${rating === "weak" ? "active-weak" : ""}" data-rate-point="${p.id}" data-val="weak">🔴 没记住</button>
          <button class="rate-btn ${rating === "fuzzy" ? "active-fuzzy" : ""}" data-rate-point="${p.id}" data-val="fuzzy">🟡 模糊</button>
          <button class="rate-btn ${rating === "mastered" ? "active-mastered" : ""}" data-rate-point="${p.id}" data-val="mastered">🟢 已掌握</button>
        </div>
      `
      : "";

    return `
      <div class="point-card ${rating ? `rated-${rating}` : ""}">
        <div class="ch-meta-row">
          <div style="display:flex;gap:5px;flex-wrap:wrap;">
            <span class="b-must">🔥 核心必考</span>
            ${p.scope === "math1" ? `<span class="b-scope-m1">仅数一</span>` : `<span class="b-example">数一/数二公共</span>`}
            ${p.proof && p.proof.length ? `<span class="b-proof">🏛️ 含证明</span>` : ""}
          </div>
          ${chapterRef ? `<span class="ch-est">${esc(chapterRef)}</span>` : ""}
        </div>
        <h4 class="pc-title">${esc(p.title)}</h4>
        <div class="pc-content">${MathRender.renderMixedText(p.content)}</div>
        ${formulasHtml}
        ${derivHtml}
        ${proofHtml}
        ${pitfallHtml}
        ${rateHtml}
      </div>
    `;
  }

  function renderExampleCard(ex, chapterRef = "") {
    return `
      <div class="example-card">
        <div class="ch-meta-row">
          <span class="b-example">📝 ${esc(ex.tag || "考研例题")}</span>
          ${chapterRef ? `<span class="ch-est">${esc(chapterRef)}</span>` : ""}
        </div>
        <h4 class="pc-title">${esc(ex.title)}</h4>
        <div class="ex-q">${MathRender.renderMixedText(ex.question)}</div>
        ${
          ex.hint
            ? `<details class="details-box details-derivation"><summary>💡 思路点拨</summary><div class="details-body"><div>${MathRender.renderMixedText(ex.hint)}</div></div></details>`
            : ""
        }
        <details class="details-box details-proof">
          <summary>📖 展开完整逐行解析与答案</summary>
          <div class="details-body">
            ${(ex.steps || []).map((st, idx) => `<div class="step-line"><strong>步骤${idx + 1}：</strong>${MathRender.renderMixedText(st)}</div>`).join("")}
            <div class="ex-ans">✅ 答案：${MathRender.renderMixedText(ex.answer)}</div>
          </div>
        </details>
      </div>
    `;
  }

  // ==================== 初始化 ====================
  async function init() {
    todayStr = MathCurve.formatLocalDate();
    state = MathStore.loadState();

    if (localStorage.getItem("kaoyan_math_theme") === "dark") {
      document.body.classList.add("dark");
      $("themeToggleBtn").textContent = "☀️";
    }

    try {
      const resp = await fetch("./data/math_chapters.json");
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      data = await resp.json();
      allChapters = data.chapters || [];
      chapterById = {};
      for (const ch of allChapters) chapterById[ch.id] = ch;
    } catch (err) {
      $("loadingView").innerHTML = `<p style="color:var(--red);padding:20px;">数据加载失败：${esc(err.message)}</p>`;
      return;
    }

    bindEvents();
    renderAll();
    $("loadingView").classList.add("hidden");

    if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1")) {
      navigator.serviceWorker.register("./sw.js").catch(() => {});
    }
  }

  function renderAll() {
    todayStr = MathCurve.formatLocalDate();
    syncExamSwitcherUI();
    renderHome();
    renderHandbook();
    renderChaptersTab();
    renderStats();
  }

  function syncExamSwitcherUI() {
    const isM2 = state.examType === "math2";
    document.querySelectorAll("#examSwitcher .es-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.exam === state.examType);
    });
    $("topSubtitle").textContent = isM2 ? "数学二 · 高数(8章)+线代(3章)" : "数学一 · 高数+线代+概率(16章)";
    $("probFilterBtn").classList.toggle("hidden", isM2);
    if (isM2 && chSubjectFilter === "概率") {
      chSubjectFilter = "all";
      document.querySelectorAll("#chSubjectFilter .filter-pill").forEach((b) => b.classList.toggle("active", b.dataset.sub === "all"));
    }
  }

  // ==================== Tab 1: 今日学习 ====================
  function renderHome() {
    const activeChs = getActiveChapters();
    const plan = MathCurve.buildDailyPlan(activeChs, state.chapterProgress, todayStr);
    const checkin = state.checkins[todayStr];
    const formulaLog = state.formulaTestLog[todayStr];
    const formulaPassed = Boolean(formulaLog && formulaLog.passed);

    const now = new Date();
    const wk = ["周日", "周一", "周二", "周三", "周四", "周五", "周六"];
    $("homeDateLabel").textContent = `${now.getFullYear()}年${now.getMonth() + 1}月${now.getDate()}日 · ${wk[now.getDay()]}`;
    $("streakCount").textContent = MathStore.calculateStreak(state.checkins, todayStr);

    $("homeNewQuota").textContent = plan.todayNewChapter ? "1" : "0";
    $("homeDueCount").textContent = plan.dueReviews.length;
    $("homeFormulaState").textContent = formulaPassed ? "✓ 已过" : "待测";

    $("homeScopeBar").textContent =
      state.examType === "math2"
        ? "当前考纲：数学二（高数 8 章 + 线代 3 章 = 11 章，已自动隐藏数一专属章节）"
        : "当前考纲：数学一（高数 10 章 + 线代 3 章 + 概率论与数理统计 3 章 = 16 章）";

    const badge = $("homeCheckinBadge");
    if (checkin?.completed && plan.totalTasksLeft === 0 && formulaPassed) {
      badge.textContent = "✓ 今日全通关";
      badge.classList.add("done");
      $("homeHeadline").textContent = `${getExamLabel()}今日章节与公式全通关！`;
    } else if (checkin?.completed) {
      badge.textContent = "✓ 已打卡";
      badge.classList.add("done");
      $("homeHeadline").textContent = formulaPassed ? "今日已打卡，可继续复盘曲线章" : "别忘了完成今日公式记忆测试！";
    } else {
      badge.textContent = "未打卡";
      badge.classList.remove("done");
      $("homeHeadline").textContent = plan.todayNewChapter
        ? `今日主线：${plan.todayNewChapter.chapterNum} · ${plan.todayNewChapter.subject.replace("（仅数一）", "")}`
        : `今日待复习 ${plan.dueReviews.length} 章`;
    }

    // 每日公式测验横幅
    const fqQueue = MathCurve.buildDailyFormulaQuiz(activeChs, state.chapterProgress, state.wrongFormulaIds, todayStr);
    const activeWrongCount = state.wrongFormulaIds.filter((id) =>
      activeChs.some((c) => (c.formulaQuizzes || []).some((q) => q.id === id))
    ).length;
    $("dailyFormulaSub").textContent = formulaPassed
      ? `${getExamLabel()}今日已通关（正确 ${formulaLog.correct}/${formulaLog.total}）· 错公式 ${activeWrongCount} 题`
      : `${getExamLabel()}待测 ${fqQueue.length} 道重点公式（含错公式 ${activeWrongCount} 题回炉）`;
    $("startDailyFormulaTestBtn").textContent = formulaPassed ? "再测一遍 ⚡" : "立即测试 →";

    // 今日新学章节
    const newBox = $("todayNewChapterContainer");
    if (plan.todayNewChapter) {
      const ch = plan.todayNewChapter;
      $("homeNewHint").textContent = `预计 ${ch.estMinutes} 分钟 · ${ch.formulaCount} 个重点公式`;
      newBox.innerHTML = `
        <div class="chapter-card">
          <div class="ch-meta-row">
            <span class="mod-tag" style="background:${ch.color}">${esc(ch.subject)} · ${esc(ch.chapterNum)}</span>
            <span class="ch-est">${esc(ch.examWeight)}</span>
          </div>
          <h3 class="ch-title">${esc(ch.title)}</h3>
          <p class="ch-summary">${esc(ch.summary)}</p>
          <div class="badges-row">
            <span class="b-formula">📐 重点公式 ×${ch.formulaCount}</span>
            <span class="b-proof">🏛️ 结论证明 ×${ch.proofCount}</span>
            <span class="b-example">📝 经典例题 ×${ch.exampleCount}</span>
            ${ch.scope === "math1" ? `<span class="b-scope-m1">数一专属</span>` : `<span class="b-must">数一/数二必考</span>`}
          </div>
          <button class="btn-primary btn-lg" data-open-chapter="${ch.id}" data-mode="new">
            开始背诵本章（公式推导 + 例题 + 测验） →
          </button>
        </div>
      `;
    } else if (plan.learnedNewToday) {
      const ch = plan.learnedNewToday;
      const nextCh = activeChs.find((c) => !state.chapterProgress[c.id] || state.chapterProgress[c.id].stage === 0);
      $("homeNewHint").textContent = "今日 1 章新学配额已达成 ✓";
      newBox.innerHTML = `
        <div class="chapter-card">
          <div class="ch-meta-row">
            <span class="mod-tag" style="background:var(--green)">✓ 今日新章已背完</span>
            <span class="ch-est">${esc(ch.chapterNum)}</span>
          </div>
          <h3 class="ch-title">${esc(ch.title)}</h3>
          <div class="dual-footer" style="margin-top:10px;">
            <button class="btn-secondary" data-open-chapter="${ch.id}" data-mode="browse">回看本章</button>
            ${
              nextCh
                ? `<button class="btn-primary" data-open-chapter="${nextCh.id}" data-mode="new">超前学 ${esc(nextCh.chapterNum)} →</button>`
                : `<button class="btn-primary" disabled>${getExamLabel()}全部章节已学完 🏆</button>`
            }
          </div>
        </div>
      `;
    } else {
      newBox.innerHTML = `<div class="chapter-card" style="text-align:center;"><h3 class="ch-title">🎉 ${getExamLabel()}全部 ${activeChs.length} 章已完成首轮学习！</h3><p class="ch-summary">请坚持每日公式测验与艾宾浩斯曲线复习。</p></div>`;
    }

    // 今日艾宾浩斯待复习章节
    const revBox = $("todayDueReviewsContainer");
    if (plan.dueReviews.length === 0) {
      $("homeDueHint").textContent = "今日无到期复习章节";
      revBox.innerHTML = `<div class="card" style="text-align:center;color:var(--text-2);font-size:13px;padding:15px;">今日暂无到期的艾宾浩斯复习章节，专注攻克今日新章与公式记忆测试！</div>`;
    } else {
      $("homeDueHint").textContent = `共 ${plan.dueReviews.length} 章到期`;
      revBox.innerHTML = plan.dueReviews
        .map(({ chapter: ch, record: rec, overdue }) => {
          const days = MathCurve.INTERVALS[Math.min(rec.stage - 1, 5)] || 30;
          return `
            <div class="review-row">
              <div style="flex:1;min-width:0;">
                <div class="ch-meta-row" style="margin-bottom:2px;">
                  <span class="mod-tag" style="background:${ch.color}">${esc(ch.chapterNum)}</span>
                  <span class="ch-est">第 ${rec.stage} 轮(${days}天)${overdue > 0 ? ` · 逾期${overdue}天` : ""}</span>
                </div>
                <div style="font-size:14px;font-weight:700;">${esc(ch.title)}</div>
              </div>
              <button class="btn-primary btn-sm" data-open-chapter="${ch.id}" data-mode="review">曲线复盘 →</button>
            </div>
          `;
        })
        .join("");
    }

    // 7 天艾宾浩斯预测柱状图
    const fc = MathCurve.forecastNext7Days(activeChs, state.chapterProgress, todayStr);
    const maxC = Math.max(3, ...fc.map((d) => d.count));
    $("forecastChart").innerHTML = fc
      .map((item, idx) => {
        const h = item.count === 0 ? 5 : Math.max(14, Math.round((item.count / maxC) * 100));
        return `
          <div class="fc-col ${idx === 0 ? "is-today" : ""}">
            <span class="fc-num">${item.count}</span>
            <div class="fc-bar-wrap"><div class="fc-bar" style="height:${h}%"></div></div>
            <span class="fc-lbl">${item.label}</span>
          </div>
        `;
      })
      .join("");

    // 分科通关进度（高数 / 线代 / 概率[仅数一]）
    const totalDone = activeChs.filter((c) => state.chapterProgress[c.id]?.stage > 0).length;
    $("subjectProgressTitle").textContent = `${getExamLabel()}分科通关进度`;
    $("overallProgressText").textContent = `${totalDone} / ${activeChs.length} 章`;

    const groups = [
      { key: "高数", label: "高等数学", color: "#2563EB" },
      { key: "线代", label: "线性代数", color: "#059669" },
    ];
    if (state.examType === "math1") {
      groups.push({ key: "概率", label: "概率论与数理统计（数一）", color: "#EA580C" });
    }
    $("subjectBars").innerHTML = groups
      .map((g) => {
        const subChs = activeChs.filter((c) => matchSubjectKey(c, g.key));
        const done = subChs.filter((c) => state.chapterProgress[c.id]?.stage > 0).length;
        const pct = subChs.length ? Math.round((done / subChs.length) * 100) : 0;
        return `
          <div>
            <div class="sb-top"><span><strong>${g.label}</strong></span><span>${done} / ${subChs.length} 章</span></div>
            <div class="sb-track"><div class="sb-fill" style="width:${pct}%;background:${g.color}"></div></div>
          </div>
        `;
      })
      .join("");
  }

  // ==================== Tab 2: 公式手册 / 证明 / 例题 ====================
  function renderHandbook() {
    const activeChs = getActiveChapters();
    const q = hbQuery.trim().toLowerCase();
    const listEl = $("handbookList");

    $("hbMaskToggleBtn").classList.toggle("hidden", hbTab !== "formulas" && hbTab !== "points");
    $("hbMaskToggleBtn").textContent = hbMask ? "👁 显示全部公式" : "🙈 开启默写遮挡";

    if (hbTab === "formulas") {
      const items = [];
      for (const ch of activeChs) {
        for (const p of ch.points) {
          for (const f of p.formulas || []) {
            const hay = `${ch.subject} ${ch.chapterNum} ${ch.title} ${p.title} ${f.name} ${f.latex} ${f.note}`.toLowerCase();
            if (!q || hay.includes(q)) items.push({ ch, f });
          }
        }
      }
      $("hbCountHint").textContent = `${getExamLabel()} · 共 ${items.length} 个重点必背公式`;
      listEl.innerHTML = items.length
        ? items.map(({ ch, f }) => renderFormulaCard(f, hbMask, `${ch.chapterNum} · ${ch.subject.replace("（仅数一）", "")}`)).join("")
        : `<div class="card" style="text-align:center;color:var(--text-2);">无匹配公式</div>`;
    } else if (hbTab === "proofs") {
      const items = [];
      for (const ch of activeChs) {
        for (const p of ch.points) {
          if (!p.proof || !p.proof.length) continue;
          const hay = `${ch.subject} ${ch.chapterNum} ${p.title} ${p.proof.join(" ")}`.toLowerCase();
          if (!q || hay.includes(q)) items.push({ ch, p });
        }
      }
      $("hbCountHint").textContent = `${getExamLabel()} · 共 ${items.length} 个重要结论严谨证明`;
      listEl.innerHTML = items.length
        ? items.map(({ ch, p }) => renderPointCard(p, false, false, `${ch.chapterNum}`)).join("")
        : `<div class="card" style="text-align:center;color:var(--text-2);">无匹配证明</div>`;
    } else if (hbTab === "examples") {
      const items = [];
      for (const ch of activeChs) {
        for (const ex of ch.examples || []) {
          const hay = `${ch.subject} ${ch.chapterNum} ${ex.title} ${ex.question}`.toLowerCase();
          if (!q || hay.includes(q)) items.push({ ch, ex });
        }
      }
      $("hbCountHint").textContent = `${getExamLabel()} · 共 ${items.length} 道经典考研例题`;
      listEl.innerHTML = items.length
        ? items.map(({ ch, ex }) => renderExampleCard(ex, `${ch.chapterNum} · ${ch.subject.replace("（仅数一）", "")}`)).join("")
        : `<div class="card" style="text-align:center;color:var(--text-2);">无匹配例题</div>`;
    } else if (hbTab === "points") {
      const items = [];
      for (const ch of activeChs) {
        for (const p of ch.points) {
          const hay = `${ch.subject} ${ch.chapterNum} ${p.title} ${p.content}`.toLowerCase();
          if (!q || hay.includes(q)) items.push({ ch, p });
        }
      }
      $("hbCountHint").textContent = `${getExamLabel()} · 共 ${items.length} 个核心必考知识点`;
      listEl.innerHTML = items.length
        ? items.map(({ ch, p }) => renderPointCard(p, hbMask, true, `${ch.chapterNum}`)).join("")
        : `<div class="card" style="text-align:center;color:var(--text-2);">无匹配考点</div>`;
    } else if (hbTab === "wrong") {
      const wrongSet = new Set(state.wrongFormulaIds);
      const items = [];
      for (const ch of activeChs) {
        for (const fq of ch.formulaQuizzes || []) {
          if (wrongSet.has(fq.id)) items.push({ ch, fq });
        }
      }
      $("hbCountHint").textContent = `${getExamLabel()}错公式本共 ${items.length} 题`;
      if (!items.length) {
        listEl.innerHTML = `<div class="card" style="text-align:center;color:var(--text-2);padding:24px;">错公式本暂无记录，继续保持！🎉</div>`;
      } else {
        listEl.innerHTML =
          `<button class="btn-amber btn-lg" style="width:100%;padding:11px;margin-bottom:4px;" id="practiceWrongFormulasBtn">⚡ 立即专练这 ${items.length} 道错公式</button>` +
          items
            .map(
              ({ ch, fq }) => `
              <div class="card" style="margin-bottom:0;">
                <div class="ch-meta-row"><span class="b-must">❌ 错公式</span><span class="ch-est">${esc(ch.chapterNum)}</span></div>
                <div style="font-size:14px;font-weight:700;margin:4px 0 8px;">${MathRender.renderMixedText(fq.prompt)}</div>
                <div class="ex-ans">✅ 正确公式：${MathRender.renderMixedText(fq.options[fq.answerIdx])}</div>
                <div style="font-size:12.5px;color:var(--text-2);margin-top:6px;">${MathRender.renderMixedText(fq.explain)}</div>
              </div>
            `
            )
            .join("");
      }
    }
  }

  // ==================== Tab 3: 分科章节大纲 ====================
  function renderChaptersTab() {
    const activeChs = getActiveChapters();
    const list = activeChs.filter((ch) => matchSubjectKey(ch, chSubjectFilter));
    $("chDirCountHint").textContent = `${getExamLabel()} · 显示 ${list.length} / ${activeChs.length} 章`;

    $("allChaptersList").innerHTML = list
      .map((ch) => {
        const rec = state.chapterProgress[ch.id];
        const statusTxt = !rec || rec.stage === 0
          ? "未开始"
          : rec.status === "mastered"
          ? "✅ 已掌握"
          : `第 ${rec.stage} 轮 · 下次 ${rec.nextReviewDate?.slice(5) || ""}`;
        return `
          <div class="chapter-card" style="margin-bottom:0;">
            <div class="ch-meta-row">
              <span class="mod-tag" style="background:${ch.color}">${esc(ch.subject)} · ${esc(ch.chapterNum)}</span>
              <span class="ch-est">${statusTxt}</span>
            </div>
            <h3 class="ch-title">${esc(ch.title)}</h3>
            <div class="badges-row" style="margin-bottom:10px;">
              <span class="b-formula">📐 公式 ×${ch.formulaCount}</span>
              <span class="b-proof">🏛️ 证明 ×${ch.proofCount}</span>
              <span class="b-example">📝 例题 ×${ch.exampleCount}</span>
              ${ch.scope === "math1" ? `<span class="b-scope-m1">仅数一</span>` : `<span class="b-must">数一/数二公共</span>`}
            </div>
            <div class="dual-footer">
              <button class="btn-secondary" data-quiz-chapter="${ch.id}">⚡ 测本章公式</button>
              <button class="btn-primary" data-open-chapter="${ch.id}" data-mode="${rec && rec.stage > 0 ? "review" : "new"}">📖 进入学习</button>
            </div>
          </div>
        `;
      })
      .join("");
  }

  // ==================== Tab 4: 曲线与日历 ====================
  function renderStats() {
    const activeChs = getActiveChapters();
    const streak = MathStore.calculateStreak(state.checkins, todayStr);
    const studied = activeChs.map((c) => state.chapterProgress[c.id]).filter((r) => r && r.stage > 0);
    const formulaDays = Object.values(state.formulaTestLog).filter((l) => l && l.passed).length;

    let retSum = 0;
    for (const r of studied) retSum += MathCurve.estimateRetention(r, todayStr);

    $("statStreak").textContent = streak;
    $("statChapters").textContent = `${studied.length}/${activeChs.length}`;
    $("statFormulaDays").textContent = formulaDays;
    $("statRetention").textContent = studied.length ? `${Math.round(retSum / studied.length)}%` : "--%";

    renderCalendar();
  }

  function renderCalendar() {
    $("calendarMonthTitle").textContent = `${calYear}年${calMonth + 1}月 打卡日历`;
    const first = new Date(calYear, calMonth, 1).getDay();
    const days = new Date(calYear, calMonth + 1, 0).getDate();
    const cells = [];
    for (let i = 0; i < first; i++) cells.push(`<div class="cal-cell empty"></div>`);
    for (let d = 1; d <= days; d++) {
      const ds = `${calYear}-${String(calMonth + 1).padStart(2, "0")}-${String(d).padStart(2, "0")}`;
      const checked = Boolean(state.checkins[ds]?.completed);
      const isToday = ds === todayStr;
      cells.push(`<div class="cal-cell${checked ? " checked" : ""}${isToday ? " today" : ""}">${d}</div>`);
    }
    $("calendarGrid").innerHTML = cells.join("");
    const total = Object.values(state.checkins).filter((c) => c?.completed).length;
    $("calTotalCheckins").textContent = `累计打卡 ${total} 天`;
  }

  // ==================== 全屏章节三步学习 ====================
  function openChapter(chapterId, mode = "new", stage = "points") {
    const ch = chapterById[chapterId];
    if (!ch) return;
    chSession = { chapter: ch, mode, stage, filter: "all", maskFormulas: false, quizAnswers: {} };
    $("chOverlayTitle").textContent = `${ch.chapterNum} ${ch.title}`;
    $("chMaskFormulaBtn").textContent = "🙈";
    $("chapterOverlay").classList.remove("hidden");
    document.body.style.overflow = "hidden";
    switchChStage(stage);
  }

  function closeChapter() {
    $("chapterOverlay").classList.add("hidden");
    document.body.style.overflow = "";
    chSession = null;
    renderAll();
  }

  function switchChStage(stage) {
    if (!chSession) return;
    chSession.stage = stage;
    $("stagePoints").classList.toggle("hidden", stage !== "points");
    $("stageExamples").classList.toggle("hidden", stage !== "examples");
    $("stageQuiz").classList.toggle("hidden", stage !== "quiz");
    $("chMaskFormulaBtn").classList.toggle("hidden", stage !== "points");

    const order = ["points", "examples", "quiz"];
    const cur = order.indexOf(stage);
    document.querySelectorAll("#chStepper .step-dot").forEach((el) => {
      const idx = order.indexOf(el.dataset.step);
      el.classList.toggle("active", idx === cur);
      el.classList.toggle("done", idx < cur);
    });

    if (stage === "points") renderChPoints();
    if (stage === "examples") renderChExamples();
    if (stage === "quiz") renderChQuiz();
  }

  function renderChPoints() {
    const ch = chSession.chapter;
    $("chSummaryBox").innerHTML = `<strong>📌 本章核心主线：</strong>${esc(ch.summary)}`;
    document.querySelectorAll("#chPointFilter .rf-pill").forEach((b) => b.classList.toggle("active", b.dataset.f === chSession.filter));

    const pts = ch.points.filter((p) => (chSession.filter === "proof" ? p.proof && p.proof.length > 0 : true));
    const rated = ch.points.filter((p) => Boolean(state.pointMastery[p.id])).length;
    $("chRatedCount").textContent = `已自评 ${rated}/${ch.points.length}`;
    $("chPointsList").innerHTML = pts.map((p) => renderPointCard(p, chSession.maskFormulas, true)).join("");
    $("stagePoints").scrollTop = 0;
  }

  function renderChExamples() {
    $("chExamplesList").innerHTML = (chSession.chapter.examples || []).map((ex) => renderExampleCard(ex)).join("");
    $("stageExamples").scrollTop = 0;
  }

  function renderChQuiz() {
    const ch = chSession.chapter;
    const keys = ["A", "B", "C", "D"];
    $("chQuizList").innerHTML = (ch.formulaQuizzes || [])
      .map((q, qIdx) => {
        const picked = chSession.quizAnswers[q.id];
        const optsHtml = q.options
          .map((opt, oIdx) => {
            let cls = "fq-opt-btn";
            if (picked !== undefined) {
              if (oIdx === q.answerIdx) cls += " ok";
              else if (oIdx === picked) cls += " err";
            }
            return `<button class="${cls}" data-ch-q="${q.id}" data-opt-idx="${oIdx}" ${picked !== undefined ? "disabled" : ""}><span class="fq-opt-key">${keys[oIdx]}</span><span>${MathRender.renderMixedText(opt)}</span></button>`;
          })
          .join("");
        const fbHtml =
          picked !== undefined
            ? `<div style="margin-top:8px;padding:9px 11px;border-radius:10px;background:var(--surface-2);font-size:12.5px;color:var(--text-2);">
                <strong style="color:${picked === q.answerIdx ? "var(--green)" : "var(--red)"}">${picked === q.answerIdx ? "✅ 记忆准确！" : "❌ 记错了（已加入错公式本）"}</strong><br/>
                ${MathRender.renderMixedText(q.explain)}
              </div>`
            : "";
        return `
          <div class="fq-question-card" style="margin-bottom:0;">
            <div class="fq-chapter-tag">公式记忆自测 ${qIdx + 1} / ${ch.formulaQuizzes.length}</div>
            <div class="fq-prompt" style="margin-bottom:10px;">${MathRender.renderMixedText(q.prompt)}</div>
            <div class="fq-options" style="margin-bottom:0;">${optsHtml}</div>
            ${fbHtml}
          </div>
        `;
      })
      .join("");

    const rec = state.chapterProgress[ch.id];
    const panel = $("chCheckinPanel");
    if (!rec || rec.stage === 0) {
      panel.innerHTML = `
        <div class="checkin-title">完成本章公式推导与例题学习后，点击打卡写入艾宾浩斯记忆曲线</div>
        <button class="btn-primary btn-lg" id="confirmChFirstBtn">✅ 完成本章打卡（明日开启第1轮复习）</button>
      `;
    } else if (rec.nextReviewDate && rec.nextReviewDate <= todayStr && rec.lastStudyDate !== todayStr) {
      const nextDays = MathCurve.INTERVALS[Math.min(rec.stage, 5)] || 30;
      panel.innerHTML = `
        <div class="checkin-title">🔁 自评本章公式与结论复盘熟练度</div>
        <div class="review-rating-grid">
          <button class="rr-btn forgot" data-ch-rev="forgot">🔴 遗忘较多<small>明日重温</small></button>
          <button class="rr-btn fuzzy" data-ch-rev="fuzzy">🟡 略显模糊<small>${rec.interval}天后巩固</small></button>
          <button class="rr-btn good" data-ch-rev="good">🟢 掌握清晰<small>${nextDays}天后下轮</small></button>
        </div>
      `;
    } else {
      panel.innerHTML = `
        <div class="checkin-title">✅ 本章已在艾宾浩斯第 ${rec.stage} 轮 · 下次复习：${rec.nextReviewDate}</div>
        <button class="btn-primary" id="finishChBrowseBtn">返回首页</button>
      `;
    }
  }

  // ==================== 每日公式记忆测试 ====================
  function startDailyFormulaTest(customItems = null) {
    const activeChs = getActiveChapters();
    const rawItems =
      customItems ||
      MathCurve.buildDailyFormulaQuiz(activeChs, state.chapterProgress, state.wrongFormulaIds, todayStr);
    if (!rawItems.length) {
      showToast("暂无可测试的公式题目");
      return;
    }

    fqSession = {
      queue: rawItems.map((it) => ({ ...it, isRetry: false })),
      totalInitial: rawItems.length,
      completed: 0,
      firstTryCorrect: 0,
      firstTryTotal: 0,
      current: null,
      answered: false,
    };

    $("fqOverlayTitle").textContent = `⚡ ${getExamLabel()}每日公式记忆测试`;
    $("formulaQuizOverlay").classList.remove("hidden");
    document.body.style.overflow = "hidden";
    loadNextFormulaQuiz();
  }

  function closeFormulaQuiz() {
    $("formulaQuizOverlay").classList.add("hidden");
    document.body.style.overflow = "";
    fqSession = null;
    renderAll();
  }

  function loadNextFormulaQuiz() {
    if (!fqSession || fqSession.queue.length === 0) {
      finishDailyFormulaTest();
      return;
    }
    fqSession.current = fqSession.queue.shift();
    fqSession.answered = false;

    const { chapter, quiz, sourceLabel, isRetry } = fqSession.current;
    $("fqProgressText").textContent = `已完成 ${fqSession.completed} · 剩余 ${fqSession.queue.length + 1} 题`;
    $("fqSourceBadge").textContent = isRetry ? "🔁 错公式回炉" : sourceLabel;
    $("fqChapterTag").textContent = `${chapter.subject} · ${chapter.chapterNum} ${chapter.title}`;
    $("fqPrompt").innerHTML = MathRender.renderMixedText(quiz.prompt);

    const keys = ["A", "B", "C", "D"];
    $("fqOptions").innerHTML = quiz.options
      .map(
        (opt, idx) =>
          `<button class="fq-opt-btn" data-fq-opt="${idx}"><span class="fq-opt-key">${keys[idx]}</span><span>${MathRender.renderMixedText(opt)}</span></button>`
      )
      .join("");
    $("fqFeedback").classList.add("hidden");
    $("fqBody").scrollTop = 0;
  }

  function handleFormulaQuizAnswer(optIdx) {
    if (!fqSession || fqSession.answered) return;
    fqSession.answered = true;
    const item = fqSession.current;
    const isOk = optIdx === item.quiz.answerIdx;

    $("fqOptions").querySelectorAll(".fq-opt-btn").forEach((btn, idx) => {
      btn.disabled = true;
      if (idx === item.quiz.answerIdx) btn.classList.add("ok");
      else if (idx === optIdx) btn.classList.add("err");
    });

    if (!item.isRetry) {
      fqSession.firstTryTotal++;
      if (isOk) fqSession.firstTryCorrect++;
    }

    if (isOk) {
      fqSession.completed++;
      if (!item.isRetry) {
        const wIdx = state.wrongFormulaIds.indexOf(item.quiz.id);
        if (wIdx >= 0) state.wrongFormulaIds.splice(wIdx, 1);
      }
      $("fqFbHeader").className = "fq-fb-head ok";
      $("fqFbHeader").textContent = item.isRetry ? "✅ 回炉记忆通过！" : "⚡ 公式记忆准确！";
    } else {
      if (!state.wrongFormulaIds.includes(item.quiz.id)) state.wrongFormulaIds.push(item.quiz.id);
      const pos = Math.min(fqSession.queue.length, 2);
      fqSession.queue.splice(pos, 0, { ...item, isRetry: true });
      $("fqFbHeader").className = "fq-fb-head err";
      $("fqFbHeader").textContent = "🔁 记错了 · 已加入错公式本与本轮回炉";
    }
    MathStore.saveState(state);

    $("fqFbExplain").innerHTML = MathRender.renderMixedText(item.quiz.explain);
    $("fqNextBtn").textContent = fqSession.queue.length === 0 ? "完成今日公式测验 🏆" : "下一题 →";
    $("fqFeedback").classList.remove("hidden");
  }

  function finishDailyFormulaTest() {
    const total = fqSession.firstTryTotal || fqSession.totalInitial;
    const correct = fqSession.firstTryCorrect;
    const acc = total ? Math.round((correct / total) * 100) : 100;

    state.formulaTestLog[todayStr] = { passed: true, total, correct };
    MathStore.recordCheckin(state, todayStr, null, true);

    $("formulaQuizOverlay").classList.add("hidden");
    document.body.style.overflow = "";
    fqSession = null;

    $("celebTitle").textContent = `⚡ ${getExamLabel()}今日公式测验通关！`;
    $("celebDesc").textContent = "高频必背公式已完成主动回忆巩固";
    $("celebBox").textContent = `首次正确率：${acc}%（${correct}/${total} 题）`;
    $("completeModal").classList.remove("hidden");
    renderAll();
  }

  // ==================== 事件绑定 ====================
  function bindEvents() {
    // 顶部数一 / 数二一键切换
    $("examSwitcher").addEventListener("click", (e) => {
      const btn = e.target.closest(".es-btn");
      if (!btn || btn.dataset.exam === state.examType) return;
      state.examType = btn.dataset.exam;
      MathStore.saveState(state);
      renderAll();
      showToast(
        state.examType === "math2"
          ? "已切换为【数学二】考纲（高数8章+线代3章，自动隐藏数一专属内容）"
          : "已切换为【数学一】考纲（高数10章+线代3章+概率论3章）"
      );
    });

    // 底部导航
    document.querySelectorAll(".nav-item").forEach((btn) => {
      btn.addEventListener("click", () => {
        const t = btn.dataset.tab;
        document.querySelectorAll(".nav-item").forEach((b) => b.classList.toggle("active", b === btn));
        document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === `tab-${t}`));
        if (t === "home") renderHome();
        if (t === "handbook") renderHandbook();
        if (t === "chapters") renderChaptersTab();
        if (t === "stats") renderStats();
      });
    });

    // 深色模式
    $("themeToggleBtn").addEventListener("click", () => {
      const dark = document.body.classList.toggle("dark");
      $("themeToggleBtn").textContent = dark ? "☀️" : "🌙";
      localStorage.setItem("kaoyan_math_theme", dark ? "dark" : "light");
    });

    $("startDailyFormulaTestBtn").addEventListener("click", () => startDailyFormulaTest());

    document.addEventListener("click", (e) => {
      const openCh = e.target.closest("[data-open-chapter]");
      if (openCh) {
        openChapter(Number(openCh.dataset.openChapter), openCh.dataset.mode || "new", "points");
        return;
      }
      const quizCh = e.target.closest("[data-quiz-chapter]");
      if (quizCh) {
        const ch = chapterById[Number(quizCh.dataset.quizChapter)];
        if (ch) startDailyFormulaTest((ch.formulaQuizzes || []).map((q) => ({ chapter: ch, quiz: q, sourceLabel: `${ch.chapterNum} 专练` })));
        return;
      }
      const maskBox = e.target.closest("[data-toggle-mask]");
      if (maskBox) {
        maskBox.classList.toggle("masked");
        return;
      }
      const rateBtn = e.target.closest("[data-rate-point]");
      if (rateBtn) {
        state.pointMastery[rateBtn.dataset.ratePoint] = rateBtn.dataset.val;
        MathStore.saveState(state);
        if (chSession && chSession.stage === "points") renderChPoints();
        else renderHandbook();
        return;
      }
      const chOpt = e.target.closest("[data-ch-q]");
      if (chOpt && chSession) {
        const qId = chOpt.dataset.chQ;
        const oIdx = Number(chOpt.dataset.optIdx);
        chSession.quizAnswers[qId] = oIdx;
        const qObj = chSession.chapter.formulaQuizzes.find((x) => x.id === qId);
        if (qObj && oIdx !== qObj.answerIdx && !state.wrongFormulaIds.includes(qId)) {
          state.wrongFormulaIds.push(qId);
          MathStore.saveState(state);
        }
        renderChQuiz();
        return;
      }
      const fqOpt = e.target.closest("[data-fq-opt]");
      if (fqOpt && fqSession) {
        handleFormulaQuizAnswer(Number(fqOpt.dataset.fqOpt));
        return;
      }
      const revBtn = e.target.closest("[data-ch-rev]");
      if (revBtn && chSession) {
        const rating = revBtn.dataset.chRev;
        const ch = chSession.chapter;
        const updated = MathCurve.completeChapterReview(state.chapterProgress[ch.id], rating, todayStr);
        state.chapterProgress[ch.id] = updated;
        MathStore.recordCheckin(state, todayStr, ch.id, false);
        closeChapter();
        $("celebTitle").textContent = "✅ 曲线复习打卡完成！";
        $("celebDesc").textContent = `《${ch.chapterNum} ${ch.title}》复盘记录已保存`;
        $("celebBox").textContent = `下次艾宾浩斯复习：${updated.nextReviewDate}（${updated.interval}天后）`;
        $("completeModal").classList.remove("hidden");
        return;
      }
      if (e.target.id === "confirmChFirstBtn" && chSession) {
        const ch = chSession.chapter;
        const updated = MathCurve.completeFirstStudy(state.chapterProgress[ch.id], ch.id, todayStr);
        state.chapterProgress[ch.id] = updated;
        MathStore.recordCheckin(state, todayStr, ch.id, false);
        closeChapter();
        $("celebTitle").textContent = "🎉 今日章节背诵打卡成功！";
        $("celebDesc").textContent = `已完成《${ch.chapterNum} ${ch.title}》公式推导与例题学习`;
        $("celebBox").textContent = `艾宾浩斯第 1 轮复习已排期：${updated.nextReviewDate}（1天后）`;
        $("completeModal").classList.remove("hidden");
        return;
      }
      if (e.target.id === "finishChBrowseBtn") {
        closeChapter();
        return;
      }
      if (e.target.id === "practiceWrongFormulasBtn") {
        const activeChs = getActiveChapters();
        const wrongSet = new Set(state.wrongFormulaIds);
        const list = [];
        for (const ch of activeChs) {
          for (const q of ch.formulaQuizzes || []) {
            if (wrongSet.has(q.id)) list.push({ chapter: ch, quiz: q, sourceLabel: "错公式专练" });
          }
        }
        startDailyFormulaTest(list);
      }
    });

    // 章节学习控制
    $("chCloseBtn").addEventListener("click", closeChapter);
    $("chMaskFormulaBtn").addEventListener("click", () => {
      if (!chSession) return;
      chSession.maskFormulas = !chSession.maskFormulas;
      $("chMaskFormulaBtn").textContent = chSession.maskFormulas ? "👁" : "🙈";
      renderChPoints();
      showToast(chSession.maskFormulas ? "已遮挡全部公式，点击公式框核对默写" : "已显示全部公式");
    });
    $("chStepper").addEventListener("click", (e) => {
      const d = e.target.closest(".step-dot");
      if (d && chSession) switchChStage(d.dataset.step);
    });
    $("chPointFilter").addEventListener("click", (e) => {
      const b = e.target.closest(".rf-pill");
      if (!b || !chSession) return;
      chSession.filter = b.dataset.f;
      renderChPoints();
    });
    $("toExamplesBtn").addEventListener("click", () => switchChStage("examples"));
    $("backToPointsBtn").addEventListener("click", () => switchChStage("points"));
    $("toChQuizBtn").addEventListener("click", () => switchChStage("quiz"));

    $("fqCloseBtn").addEventListener("click", closeFormulaQuiz);
    $("fqNextBtn").addEventListener("click", loadNextFormulaQuiz);

    // 手册搜索与切换
    let stimer = null;
    $("hbSearchInput").addEventListener("input", (e) => {
      hbQuery = e.target.value;
      $("hbClearBtn").classList.toggle("hidden", !hbQuery);
      clearTimeout(stimer);
      stimer = setTimeout(renderHandbook, 120);
    });
    $("hbClearBtn").addEventListener("click", () => {
      hbQuery = "";
      $("hbSearchInput").value = "";
      $("hbClearBtn").classList.add("hidden");
      renderHandbook();
    });
    $("hbFilterRow").addEventListener("click", (e) => {
      const p = e.target.closest(".filter-pill");
      if (!p) return;
      hbTab = p.dataset.tab;
      document.querySelectorAll("#hbFilterRow .filter-pill").forEach((b) => b.classList.toggle("active", b === p));
      renderHandbook();
    });
    $("hbMaskToggleBtn").addEventListener("click", () => {
      hbMask = !hbMask;
      renderHandbook();
    });

    // 分科目录筛选
    $("chSubjectFilter").addEventListener("click", (e) => {
      const p = e.target.closest(".filter-pill");
      if (!p) return;
      chSubjectFilter = p.dataset.sub;
      document.querySelectorAll("#chSubjectFilter .filter-pill").forEach((b) => b.classList.toggle("active", b === p));
      renderChaptersTab();
    });

    // 日历翻月 & 弹窗关闭
    $("calPrevBtn").addEventListener("click", () => {
      calMonth--;
      if (calMonth < 0) { calMonth = 11; calYear--; }
      renderCalendar();
    });
    $("calNextBtn").addEventListener("click", () => {
      calMonth++;
      if (calMonth > 11) { calMonth = 0; calYear++; }
      renderCalendar();
    });
    $("celebOkBtn").addEventListener("click", () => $("completeModal").classList.add("hidden"));

    // 备份导入导出重置
    $("exportDataBtn").addEventListener("click", () => {
      const blob = new Blob([MathStore.exportBackupJson(state)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `kaoyan-math-backup-${todayStr}.json`;
      a.click();
      URL.revokeObjectURL(url);
      showToast("已导出考研数学备份 📤");
    });
    $("importDataBtn").addEventListener("click", () => $("importFileInput").click());
    $("importFileInput").addEventListener("change", (e) => {
      const file = e.target.files?.[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        try {
          state = MathStore.importBackupJson(String(reader.result));
          renderAll();
          showToast("学习进度已恢复 ✓");
        } catch (err) {
          showToast(`导入失败：${err.message}`);
        }
      };
      reader.readAsText(file);
      e.target.value = "";
    });
    $("resetProgressBtn").addEventListener("click", () => {
      if (!confirm("确定清空所有考研数学背诵记录、错公式本与打卡日历吗？")) return;
      state = MathStore.resetAll();
      renderAll();
      showToast("所有记录已清空");
    });
  }

  document.addEventListener("DOMContentLoaded", init);
})();
