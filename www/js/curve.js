/**
 * 考研数学（支持数一 / 数二动态切换）艾宾浩斯记忆曲线 + 每日公式测试调度引擎
 * 标准复习节点：[1, 2, 4, 7, 15, 30] 天
 */
(function (root) {
  const MS_PER_DAY = 86400000;
  const INTERVALS = [1, 2, 4, 7, 15, 30];

  function formatLocalDate(date = new Date()) {
    const y = date.getFullYear();
    const m = String(date.getMonth() + 1).padStart(2, "0");
    const d = String(date.getDate()).padStart(2, "0");
    return `${y}-${m}-${d}`;
  }

  function addDays(dateStr, days) {
    const [y, m, d] = dateStr.split("-").map(Number);
    const dt = new Date(y, m - 1, d);
    dt.setDate(dt.getDate() + days);
    return formatLocalDate(dt);
  }

  function diffDays(fromStr, toStr) {
    const [y1, m1, d1] = fromStr.split("-").map(Number);
    const [y2, m2, d2] = toStr.split("-").map(Number);
    return Math.round((Date.UTC(y2, m2 - 1, d2) - Date.UTC(y1, m1 - 1, d1)) / MS_PER_DAY);
  }

  /**
   * 按所选考卷类型（math1 / math2）过滤章节
   */
  function filterChaptersByExam(allChapters, examType = "math1") {
    if (examType === "math2") {
      return allChapters.filter((ch) => ch.scope !== "math1");
    }
    return allChapters.slice();
  }

  function createChapterRecord(chapterId) {
    return {
      chapterId,
      stage: 0,
      interval: 0,
      firstStudyDate: null,
      lastStudyDate: null,
      nextReviewDate: null,
      reviewCount: 0,
      status: "new",
    };
  }

  function completeFirstStudy(prev, chapterId, todayStr = formatLocalDate()) {
    const rec = { ...createChapterRecord(chapterId), ...(prev || {}) };
    rec.firstStudyDate = rec.firstStudyDate || todayStr;
    rec.lastStudyDate = todayStr;
    rec.stage = 1;
    rec.interval = INTERVALS[0];
    rec.nextReviewDate = addDays(todayStr, rec.interval);
    rec.status = "learning";
    return rec;
  }

  function completeChapterReview(prev, rating = "good", todayStr = formatLocalDate()) {
    const rec = { ...createChapterRecord(prev?.chapterId), ...(prev || {}) };
    rec.lastStudyDate = todayStr;
    rec.reviewCount = (rec.reviewCount || 0) + 1;

    let nextStage = rec.stage || 1;
    if (rating === "forgot") {
      nextStage = 1;
      rec.interval = INTERVALS[0];
      rec.status = "learning";
    } else if (rating === "fuzzy") {
      nextStage = Math.max(1, Math.min(nextStage, INTERVALS.length));
      rec.interval = INTERVALS[nextStage - 1];
      rec.status = nextStage >= 3 ? "review" : "learning";
    } else {
      nextStage += 1;
      if (nextStage > INTERVALS.length) {
        rec.stage = INTERVALS.length + 1;
        rec.interval = 30;
        rec.nextReviewDate = addDays(todayStr, 30);
        rec.status = "mastered";
        return rec;
      }
      rec.interval = INTERVALS[nextStage - 1];
      rec.status = nextStage >= 3 ? "review" : "learning";
    }

    rec.stage = nextStage;
    rec.nextReviewDate = addDays(todayStr, rec.interval);
    return rec;
  }

  function estimateRetention(rec, todayStr = formatLocalDate()) {
    if (!rec || !rec.lastStudyDate || !rec.interval) return 0;
    const elapsed = Math.max(0, diffDays(rec.lastStudyDate, todayStr));
    const stability = Math.max(1, rec.interval / 0.18);
    return Math.round(Math.max(12, Math.min(100, Math.exp(-elapsed / stability) * 100)));
  }

  function buildDailyPlan(activeChapters, chapterProgress, todayStr = formatLocalDate()) {
    const dueReviews = [];
    let learnedNewToday = null;

    for (const ch of activeChapters) {
      const rec = chapterProgress[ch.id];
      if (!rec) continue;
      if (rec.firstStudyDate === todayStr) learnedNewToday = ch;
      if (rec.nextReviewDate && rec.nextReviewDate <= todayStr && rec.lastStudyDate !== todayStr) {
        dueReviews.push({
          chapter: ch,
          record: rec,
          overdue: diffDays(rec.nextReviewDate, todayStr),
        });
      }
    }
    dueReviews.sort((a, b) => b.overdue - a.overdue || a.record.stage - b.record.stage);

    let todayNewChapter = null;
    if (!learnedNewToday) {
      todayNewChapter = activeChapters.find((ch) => !chapterProgress[ch.id] || chapterProgress[ch.id].stage === 0) || null;
    }

    return {
      todayNewChapter,
      learnedNewToday,
      dueReviews,
      totalTasksLeft: (todayNewChapter ? 1 : 0) + dueReviews.length,
    };
  }

  function buildDailyFormulaQuiz(activeChapters, chapterProgress, wrongIds = [], todayStr = formatLocalDate()) {
    const plan = buildDailyPlan(activeChapters, chapterProgress, todayStr);
    const chosen = [];
    const seen = new Set();

    const pushQ = (ch, q, sourceLabel) => {
      if (seen.has(q.id)) return;
      seen.add(q.id);
      chosen.push({ chapter: ch, quiz: q, sourceLabel });
    };

    const wrongSet = new Set(wrongIds || []);
    for (const ch of activeChapters) {
      for (const q of ch.formulaQuizzes || []) {
        if (wrongSet.has(q.id)) pushQ(ch, q, "错公式回炉");
      }
    }

    for (const it of plan.dueReviews) {
      for (const q of it.chapter.formulaQuizzes || []) {
        pushQ(it.chapter, q, `${it.chapter.chapterNum} 曲线复习`);
      }
    }

    const activeNew = plan.todayNewChapter || plan.learnedNewToday;
    if (activeNew) {
      for (const q of activeNew.formulaQuizzes || []) {
        pushQ(activeNew, q, `${activeNew.chapterNum} 今日重点`);
      }
    }

    if (chosen.length < 6) {
      for (const ch of activeChapters) {
        for (const q of ch.formulaQuizzes || []) {
          pushQ(ch, q, `${ch.chapterNum} 高频公式`);
          if (chosen.length >= 6) break;
        }
        if (chosen.length >= 6) break;
      }
    }
    return chosen.slice(0, 10);
  }

  function forecastNext7Days(activeChapters, chapterProgress, todayStr = formatLocalDate()) {
    const map = {};
    for (const ch of activeChapters) map[ch.id] = ch;

    const out = [];
    for (let i = 0; i < 7; i++) {
      const target = addDays(todayStr, i);
      const list = [];
      for (const id in chapterProgress) {
        const rec = chapterProgress[id];
        if (!rec || !rec.nextReviewDate || !map[rec.chapterId]) continue;
        if (i === 0) {
          if (rec.nextReviewDate <= todayStr && rec.lastStudyDate !== todayStr) list.push(map[rec.chapterId]);
        } else if (rec.nextReviewDate === target) {
          list.push(map[rec.chapterId]);
        }
      }
      out.push({
        date: target,
        label: i === 0 ? "今日" : i === 1 ? "明日" : target.slice(5),
        count: list.length,
        chapters: list,
      });
    }
    return out;
  }

  const api = {
    INTERVALS,
    formatLocalDate,
    addDays,
    diffDays,
    filterChaptersByExam,
    createChapterRecord,
    completeFirstStudy,
    completeChapterReview,
    estimateRetention,
    buildDailyPlan,
    buildDailyFormulaQuiz,
    forecastNext7Days,
  };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  } else {
    root.MathCurve = api;
  }
})(typeof window !== "undefined" ? window : globalThis);
