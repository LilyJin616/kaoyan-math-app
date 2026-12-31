/**
 * 考研数学本地存储（保留当前数一/数二切换偏好、章节曲线、错公式本与打卡日历）
 */
(function (root) {
  const KEY = "kaoyan_math_state_v1";

  function getDefaultState() {
    return {
      version: 1,
      examType: "math1", // 'math1' (数学一: 高数10+线代3+概率3=16章) | 'math2' (数学二: 高数8+线代3=11章)
      chapterProgress: {},
      pointMastery: {},
      wrongFormulaIds: [],
      formulaTestLog: {},
      checkins: {},
    };
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(KEY);
      if (!raw) return getDefaultState();
      const parsed = JSON.parse(raw);
      const base = getDefaultState();
      return {
        ...base,
        ...parsed,
        examType: parsed.examType === "math2" ? "math2" : "math1",
        chapterProgress: parsed.chapterProgress || {},
        pointMastery: parsed.pointMastery || {},
        wrongFormulaIds: Array.isArray(parsed.wrongFormulaIds) ? parsed.wrongFormulaIds : [],
        formulaTestLog: parsed.formulaTestLog || {},
        checkins: parsed.checkins || {},
      };
    } catch (e) {
      return getDefaultState();
    }
  }

  function saveState(state) {
    try {
      localStorage.setItem(KEY, JSON.stringify(state));
      return true;
    } catch (e) {
      return false;
    }
  }

  function recordCheckin(state, todayStr, chapterId = null, formulaTested = false) {
    const prev = state.checkins[todayStr] || { completed: true, chapters: [], formulaTested: false };
    prev.completed = true;
    if (chapterId && !prev.chapters.includes(chapterId)) prev.chapters.push(chapterId);
    if (formulaTested) prev.formulaTested = true;
    state.checkins[todayStr] = prev;
    saveState(state);
  }

  function calculateStreak(checkins, todayStr) {
    let streak = 0;
    let cur = todayStr;
    if (!checkins[cur] || !checkins[cur].completed) {
      cur = root.MathCurve.addDays(todayStr, -1);
    }
    while (checkins[cur] && checkins[cur].completed) {
      streak++;
      cur = root.MathCurve.addDays(cur, -1);
    }
    return streak;
  }

  function exportBackupJson(state) {
    return JSON.stringify({ app: "KaoyanMathI_II", exportedAt: new Date().toISOString(), state }, null, 2);
  }

  function importBackupJson(text) {
    const parsed = JSON.parse(text);
    const incoming = parsed.state || parsed;
    if (!incoming || typeof incoming.chapterProgress !== "object") {
      throw new Error("无效的备份文件格式");
    }
    const merged = { ...getDefaultState(), ...incoming };
    saveState(merged);
    return merged;
  }

  function resetAll() {
    const fresh = getDefaultState();
    saveState(fresh);
    return fresh;
  }

  root.MathStore = {
    loadState,
    saveState,
    recordCheckin,
    calculateStreak,
    exportBackupJson,
    importBackupJson,
    resetAll,
  };
})(typeof window !== "undefined" ? window : globalThis);
