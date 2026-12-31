/**
 * 离线 KaTeX 数学公式渲染封装
 */
(function (root) {
  function esc(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderLatexBlock(latex) {
    if (typeof root.katex !== "undefined") {
      try {
        return root.katex.renderToString(String(latex || ""), {
          displayMode: true,
          throwOnError: false,
          strict: false,
        });
      } catch (e) {}
    }
    return `<code>${esc(latex)}</code>`;
  }

  function renderMixedText(text) {
    const raw = String(text || "");
    if (typeof root.katex === "undefined") return esc(raw);
    const out = [];
    let i = 0;
    while (i < raw.length) {
      if (raw[i] === "$") {
        const isBlock = raw[i + 1] === "$";
        const delim = isBlock ? "$$" : "$";
        const end = raw.indexOf(delim, i + delim.length);
        if (end !== -1) {
          const expr = raw.slice(i + delim.length, end);
          try {
            out.push(root.katex.renderToString(expr, { displayMode: isBlock, throwOnError: false, strict: false }));
          } catch (e) {
            out.push(esc(expr));
          }
          i = end + delim.length;
          continue;
        }
      }
      const next = raw.indexOf("$", i + 1);
      if (next === -1) {
        out.push(esc(raw.slice(i)));
        break;
      } else {
        out.push(esc(raw.slice(i, next)));
        i = next;
      }
    }
    return out.join("");
  }

  root.MathRender = { renderLatexBlock, renderMixedText };
})(typeof window !== "undefined" ? window : globalThis);
