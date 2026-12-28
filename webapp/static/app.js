const initialParams = new URLSearchParams(window.location.search);

const I18N = {
  en: {
    skip_link: "Skip to optical viewport",
    app_title: "Image Processing Toolset",
    app_subtitle: "Comparative pixel & kernel bench",
    tab_filters: "Spatial filters",
    tab_perspective: "Perspective homography",
    tab_search: "Template search",
    hide_code: "Hide code",
    show_code: "Show code",
    repo_link: "Source repository",
    specimen_heading: "Specimen",
    upload_file: "Upload file…",
    reset_btn: "Reset",
    operation_heading: "Operation",
    all_families: "All families",
    params_heading: "Kernel & parameters",
    backend_label: "Execution backend",
    eng_both: "Compare both",
    eng_alg: "Python loop",
    res_cap_label: "Working resolution cap",
    apply_op_btn: "Apply operation",
    persp_heading: "Projective quadrangle",
    reset_plate_btn: "Reset plate preset",
    persp_help: "Drag handles 1–4 on the specimen or enter pixel coordinates to solve the 8×8 projective linear system.",
    upload_persp_btn: "Upload perspective image…",
    corners_heading: "Corner correspondence",
    src_xy: "Source (x, y)",
    dst_xy: "Target (X, Y)",
    solve_persp_btn: "Solve homography",
    matrix_heading: "Projective matrix H",
    pairs_heading: "Evaluation pairs",
    preset1_title: "Glyph “M” localization",
    preset2_title: "Sub-region patch correlation",
    custom_pair_heading: "Custom pair & threshold",
    upload_scene_btn: "Upload scene image…",
    upload_tpl_btn: "Upload template patch…",
    thr_label: "Acceptance threshold",
    find_matches_btn: "Find template matches",
    query_tpl_heading: "Query template",
    layout_triptych: "Triptych",
    layout_curtain: "Split curtain",
    pane_source: "Source specimen",
    pane_scratch: "From-scratch Python",
    pane_opencv: "OpenCV C++",
    save_btn: "Save",
    curtain_pair_label: "Curtain comparison:",
    pair_input_alg: "Source specimen vs. From-scratch Python",
    pair_alg_cv: "From-scratch Python vs. OpenCV C++",
    pair_input_cv: "Source specimen vs. OpenCV C++",
    badge_source: "Source",
    pane_quad: "Interactive source quadrilateral",
    pane_forward: "Forward mapping",
    pane_inverse: "Inverse bilinear warp",
    pane_ncc: "Normalized cross-correlation detections",
    pane_surface: "Sliding-window correlation surface",
    inferno_map: "Inferno colormap",
    scope_fn: "Function",
    scope_full: "Full file",
    expand_btn: "Expand",
    collapse_btn: "Collapse",
    copy_btn: "Copy code",
    copied_btn: "Copied",
    computing: "Computing…",
    cpp_factor: "C++ factor",
    system_key: "System",
    detections_key: "Detections",
    matches_word: "matches",
    persp_stage_title: "4-point projective homography",
    persp_stage_sub: "Perspektif Düzeltme",
    search_stage_title: "2D spatial cross-correlation",
    search_stage_sub: "İmge Arama",
    categories: {
      "Point & intensity": "Point & intensity",
      "Spatial smoothing": "Spatial smoothing",
      "Gradients & kernels": "Gradients & kernels",
      "Geometry & resampling": "Geometry & resampling",
      "Binary morphology": "Binary morphology",
    },
    params: {
      "Threshold T": "Threshold T",
      "Gain α": "Gain α",
      "Slope a": "Slope a",
      "Bias b": "Bias b",
      "Kernel k": "Kernel k",
      "Sigma σ": "Sigma σ",
      "Amount k": "Amount k",
      "Angle (°)": "Angle (°)",
      "Offset Δx (px)": "Offset Δx (px)",
      "Offset Δy (px)": "Offset Δy (px)",
      "Scale s": "Scale s",
      "Divisor s": "Divisor s",
    },
  },
  tr: {
    skip_link: "Optik görünüme geç",
    app_title: "Görüntü İşleme Araç Seti",
    app_subtitle: "Karşılaştırmalı piksel ve çekirdek tezgâhı",
    tab_filters: "Uzamsal filtreler",
    tab_perspective: "Perspektif homografi",
    tab_search: "Şablon arama",
    hide_code: "Kodu gizle",
    show_code: "Kodu göster",
    repo_link: "Kaynak repo",
    specimen_heading: "Örnek görüntü",
    upload_file: "Dosya yükle…",
    reset_btn: "Sıfırla",
    operation_heading: "Operasyon",
    all_families: "Tüm filtre aileleri",
    params_heading: "Çekirdek ve parametreler",
    backend_label: "Çalıştırma motoru",
    eng_both: "İkisini kıyasla",
    eng_alg: "Saf Python",
    res_cap_label: "İşleme çözünürlük sınırı",
    apply_op_btn: "Operasyonu uygula",
    persp_heading: "Projektif dörtgen",
    reset_plate_btn: "Plaka ön-ayarını yükle",
    persp_help: "8×8 doğrusal homografi sistemini çözmek için görüntü üzerindeki 1–4 köşe tutamaçlarını sürükleyin veya koordinat girin.",
    upload_persp_btn: "Perspektif görüntüsü yükle…",
    corners_heading: "Köşe eşlemeleri",
    src_xy: "Kaynak (x, y)",
    dst_xy: "Hedef (X, Y)",
    solve_persp_btn: "Homografiyi çöz",
    matrix_heading: "Projektif H matrisi",
    pairs_heading: "Hazır test çiftleri",
    preset1_title: "“M” harfi konumlandırma",
    preset2_title: "Alt bölge şablon korelasyonu",
    custom_pair_heading: "Özel çift ve eşik değeri",
    upload_scene_btn: "Ana sahne görüntüsü yükle…",
    upload_tpl_btn: "Aranacak şablonu yükle…",
    thr_label: "Kabul eşiği",
    find_matches_btn: "Şablon eşleşmelerini bul",
    query_tpl_heading: "Aranan şablon",
    layout_triptych: "Üçlü görünüm",
    layout_curtain: "Bölünmüş perde",
    pane_source: "Kaynak görüntü",
    pane_scratch: "Sıfırdan Python",
    pane_opencv: "OpenCV C++",
    save_btn: "İndir",
    curtain_pair_label: "Perde karşılaştırması:",
    pair_input_alg: "Kaynak görüntü ↔ Sıfırdan Python",
    pair_alg_cv: "Sıfırdan Python ↔ OpenCV C++",
    pair_input_cv: "Kaynak görüntü ↔ OpenCV C++",
    badge_source: "Kaynak",
    pane_quad: "Etkileşimli kaynak dörtgeni",
    pane_forward: "İleri piksel eşleme",
    pane_inverse: "Ters bilineer bükme",
    pane_ncc: "Normalize çapraz korelasyon tespitleri",
    pane_surface: "Kayan pencere korelasyon yüzeyi",
    inferno_map: "Inferno ısı haritası",
    scope_fn: "Fonksiyon",
    scope_full: "Tam dosya",
    expand_btn: "Büyüt",
    collapse_btn: "Küçült",
    copy_btn: "Kodu kopyala",
    copied_btn: "Kopyalandı",
    computing: "Hesaplanıyor…",
    cpp_factor: "C++ hız çarpanı",
    system_key: "Sistem",
    detections_key: "Tespit",
    matches_word: "eşleşme",
    persp_stage_title: "4 noktalı projektif homografi",
    persp_stage_sub: "4-point projective homography",
    search_stage_title: "2B uzamsal çapraz korelasyon",
    search_stage_sub: "2D spatial cross-correlation",
    categories: {
      "Point & intensity": "Nokta ve parlaklık işlemleri",
      "Spatial smoothing": "Uzamsal yumuşatma",
      "Gradients & kernels": "Gradyan ve çekirdekler",
      "Geometry & resampling": "Geometri ve yeniden örnekleme",
      "Binary morphology": "İkili morfoloji",
    },
    params: {
      "Threshold T": "Eşik değeri (T)",
      "Gain α": "Çarpan (α)",
      "Slope a": "Kontrast eğimi (a)",
      "Bias b": "Parlaklık kayması (b)",
      "Kernel k": "Çekirdek boyutu (k)",
      "Sigma σ": "Sigma (σ)",
      "Amount k": "Keskinlik katsayısı (k)",
      "Angle (°)": "Dönme açısı (°)",
      "Offset Δx (px)": "Yatay kayma Δx (px)",
      "Offset Δy (px)": "Dikey kayma Δy (px)",
      "Scale s": "Yakınlaştırma (s)",
      "Divisor s": "Küçültme böleni (s)",
    },
  },
};

const savedLang = localStorage.getItem("ipt_lang");
const initialLang = initialParams.get("lang") || (savedLang === "tr" || savedLang === "en" ? savedLang : "tr");

const state = {
  lang: initialLang === "tr" ? "tr" : "en",
  mode: initialParams.get("mode") || "filters",
  operations: [],
  samples: [],
  selectedCategory: "ALL",
  selectedOpId: initialParams.get("op") || "sobel",
  selectedSample: "image2.png",
  uploadedFile: null,
  engine: "both",
  maxDim: 512,
  paramValues: {},
  viewportLayout: "grid",
  wipePercent: 50,
  lastFilterResult: null,

  codeVisible: true,
  codeExpanded: false,
  codeScope: "snippet",
  sourceTabs: [],
  activeSourceTabId: initialParams.get("code") || "models",

  perspSample: "plaka.png",
  perspFile: null,
  perspWidth: 800,
  perspHeight: 600,
  srcPts: [
    [132, 204],
    [608, 208],
    [602, 360],
    [122, 316],
  ],
  dstPts: [
    [120, 200],
    [620, 200],
    [620, 350],
    [120, 350],
  ],
  perspInitialized: false,

  searchSceneSample: "imge1.png",
  searchTplSample: "imge2.png",
  searchSceneFile: null,
  searchTplFile: null,
  searchThreshold: 0.75,
  searchInitialized: false,
};

function t(key) {
  return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
}

function syncUrl() {
  const params = new URLSearchParams();
  params.set("lang", state.lang);
  params.set("mode", state.mode);
  if (state.mode === "filters") {
    params.set("op", state.selectedOpId);
  }
  if (state.activeSourceTabId) {
    params.set("code", state.activeSourceTabId);
  }
  window.history.replaceState(null, "", `?${params.toString()}`);
}

function setStatus(busy, message) {
  const el = document.getElementById("status-indicator");
  document.getElementById("status-text").textContent = message || t("computing");
  el.classList.toggle("hidden", !busy);
}

function escapeHtml(raw) {
  return raw.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function applyLanguage() {
  document.documentElement.lang = state.lang;
  localStorage.setItem("ipt_lang", state.lang);

  document.querySelectorAll("#lang-switch .switch-opt").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.lang === state.lang);
  });

  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (key) el.textContent = t(key);
  });

  document.getElementById("toggle-code-btn").textContent = state.codeVisible ? t("hide_code") : t("show_code");
  document.getElementById("expand-code-btn").textContent = state.codeExpanded ? t("collapse_btn") : t("expand_btn");

  const wipeSel = document.getElementById("wipe-pair-select");
  const prevWipeVal = wipeSel.value || "input_alg";
  wipeSel.innerHTML = `
    <option value="input_alg">${t("pair_input_alg")}</option>
    <option value="alg_cv">${t("pair_alg_cv")}</option>
    <option value="input_cv">${t("pair_input_cv")}</option>
  `;
  wipeSel.value = prevWipeVal;

  if (state.operations.length > 0) {
    renderCategories();
    renderOperations();
    const op = state.operations.find((o) => o.id === state.selectedOpId);
    if (op) {
      renderParamControls(op, true);
      if (state.mode === "filters") {
        updateStageHeaderForOp(op);
      }
    }
  }

  if (state.mode === "perspective") {
    document.getElementById("stage-title").textContent = t("persp_stage_title");
    document.getElementById("stage-tr-subtitle").textContent = t("persp_stage_sub");
    document.getElementById("metric-extra-key").textContent = t("system_key");
  } else if (state.mode === "search") {
    document.getElementById("stage-title").textContent = t("search_stage_title");
    document.getElementById("stage-tr-subtitle").textContent = t("search_stage_sub");
    document.getElementById("metric-extra-key").textContent = t("detections_key");
  } else {
    document.getElementById("metric-extra-key").textContent = t("cpp_factor");
  }

  renderSourceInspector();
  updateWipeImages();
  syncUrl();
}

document.querySelectorAll("#lang-switch .switch-opt").forEach((btn) => {
  btn.addEventListener("click", () => {
    state.lang = btn.dataset.lang === "tr" ? "tr" : "en";
    applyLanguage();
  });
});

function updateStageHeaderForOp(op) {
  if (state.lang === "tr") {
    document.getElementById("stage-title").textContent = op.tr_name;
    document.getElementById("stage-tr-subtitle").textContent = op.name;
  } else {
    document.getElementById("stage-title").textContent = op.name;
    document.getElementById("stage-tr-subtitle").textContent = op.tr_name;
  }
}

// ---------------- Syntax Highlighting & Source Inspector ----------------
function highlightLineHtml(codeText, language) {
  if (window.hljs && window.hljs.getLanguage(language)) {
    return window.hljs.highlight(codeText, { language, ignoreIllegals: true }).value;
  }
  return escapeHtml(codeText);
}

async function loadSourceInspector(targetId) {
  try {
    const res = await fetch(`/api/source/${encodeURIComponent(targetId)}`);
    if (!res.ok) return;
    const data = await res.json();
    state.sourceTabs = data.tabs || [];
    if (!state.sourceTabs.some((t) => t.id === state.activeSourceTabId)) {
      state.activeSourceTabId = state.sourceTabs[0] ? state.sourceTabs[0].id : "";
    }
    renderSourceInspector();
  } catch (_) {}
}

function renderSourceInspector() {
  const tabsEl = document.getElementById("code-file-tabs");
  const tbody = document.getElementById("code-tbody");
  const locEl = document.getElementById("code-line-meta");

  tabsEl.innerHTML = "";
  state.sourceTabs.forEach((tab) => {
    const roleLabel = state.lang === "tr" && tab.tr_role ? tab.tr_role : tab.role;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.role = "tab";
    btn.ariaSelected = String(tab.id === state.activeSourceTabId);
    btn.className = `code-tab ${tab.id === state.activeSourceTabId ? "active" : ""}`;
    btn.innerHTML = `<span>${tab.title}</span><small>${roleLabel}</small>`;
    btn.addEventListener("click", () => {
      state.activeSourceTabId = tab.id;
      syncUrl();
      renderSourceInspector();
    });
    tabsEl.appendChild(btn);
  });

  const activeTab = state.sourceTabs.find((t) => t.id === state.activeSourceTabId);
  if (!activeTab) {
    tbody.innerHTML = `<tr><td class="code-ln">1</td><td class="code-src"># —</td></tr>`;
    locEl.textContent = "";
    return;
  }

  const isFull = state.codeScope === "full";
  const rawCode = isFull ? activeTab.full_file : activeTab.snippet;
  const startOffset = isFull ? 1 : activeTab.start_line;
  locEl.textContent = `${activeTab.file}:${activeTab.start_line}–${activeTab.end_line}`;

  const highlightedBlock = highlightLineHtml(rawCode, activeTab.language);
  const htmlLines = highlightedBlock.split("\n");

  let firstHighlightedRowId = null;
  tbody.innerHTML = htmlLines
    .map((lineHtml, idx) => {
      const lineNumber = startOffset + idx;
      const inRange = isFull && lineNumber >= activeTab.start_line && lineNumber <= activeTab.end_line;
      const rowId = inRange && !firstHighlightedRowId ? (firstHighlightedRowId = "active-fn-anchor") : "";
      return (
        `<tr ${rowId ? `id="${rowId}"` : ""} class="code-line-row ${inRange ? "in-range" : ""}">` +
        `<td class="code-ln">${lineNumber}</td>` +
        `<td class="code-src">${lineHtml || " "}</td>` +
        `</tr>`
      );
    })
    .join("");

  const scroller = document.getElementById("code-scroll-container");
  if (isFull && firstHighlightedRowId) {
    const anchor = document.getElementById(firstHighlightedRowId);
    if (anchor) anchor.scrollIntoView({ block: "center" });
  } else {
    scroller.scrollTop = 0;
  }
}

document.querySelectorAll("#code-scope-switch .switch-opt").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("#code-scope-switch .switch-opt").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    state.codeScope = btn.dataset.scope;
    renderSourceInspector();
  });
});

document.getElementById("toggle-code-btn").addEventListener("click", (e) => {
  state.codeVisible = !state.codeVisible;
  document.getElementById("code-drawer").classList.toggle("hidden", !state.codeVisible);
  e.currentTarget.textContent = state.codeVisible ? t("hide_code") : t("show_code");
  e.currentTarget.setAttribute("aria-pressed", String(state.codeVisible));
});

document.getElementById("expand-code-btn").addEventListener("click", (e) => {
  state.codeExpanded = !state.codeExpanded;
  document.getElementById("code-drawer").classList.toggle("expanded", state.codeExpanded);
  e.currentTarget.textContent = state.codeExpanded ? t("collapse_btn") : t("expand_btn");
});

document.getElementById("copy-code-btn").addEventListener("click", async (e) => {
  const activeTab = state.sourceTabs.find((t) => t.id === state.activeSourceTabId);
  if (!activeTab) return;
  const btn = e.currentTarget;
  const textToCopy = state.codeScope === "full" ? activeTab.full_file : activeTab.snippet;
  await navigator.clipboard.writeText(textToCopy);
  btn.textContent = t("copied_btn");
  setTimeout(() => {
    btn.textContent = t("copy_btn");
  }, 1400);
});

// ---------------- Mode Navigation ----------------
function activateMode(mode) {
  state.mode = mode;
  document.querySelectorAll(".mode-tab").forEach((b) => {
    b.classList.toggle("active", b.dataset.mode === mode);
  });

  document.getElementById("rail-filters").classList.toggle("active", mode === "filters");
  document.getElementById("rail-perspective").classList.toggle("active", mode === "perspective");
  document.getElementById("rail-search").classList.toggle("active", mode === "search");
  document.getElementById("view-layout-controls").classList.toggle("hidden", mode !== "filters");

  document.getElementById("view-filters-grid").classList.toggle(
    "active",
    mode === "filters" && state.viewportLayout === "grid"
  );
  document.getElementById("view-filters-wipe").classList.toggle(
    "active",
    mode === "filters" && state.viewportLayout === "wipe"
  );
  document.getElementById("view-perspective").classList.toggle("active", mode === "perspective");
  document.getElementById("view-search").classList.toggle("active", mode === "search");

  syncUrl();

  if (mode === "filters") {
    const op = state.operations.find((o) => o.id === state.selectedOpId);
    if (op) updateStageHeaderForOp(op);
    loadSourceInspector(state.selectedOpId);
  } else if (mode === "perspective") {
    document.getElementById("stage-title").textContent = t("persp_stage_title");
    document.getElementById("stage-tr-subtitle").textContent = t("persp_stage_sub");
    loadSourceInspector("perspective");
    if (!state.perspInitialized) {
      state.perspInitialized = true;
      loadPerspectivePreset();
    }
  } else if (mode === "search") {
    document.getElementById("stage-title").textContent = t("search_stage_title");
    document.getElementById("stage-tr-subtitle").textContent = t("search_stage_sub");
    loadSourceInspector("search");
    if (!state.searchInitialized) {
      state.searchInitialized = true;
      runVisualSearch();
    }
  }
}

document.querySelectorAll(".mode-tab").forEach((btn) => {
  btn.addEventListener("click", () => activateMode(btn.dataset.mode));
});

// ---------------- Viewport Layout & Split Curtain ----------------
document.querySelectorAll("#view-layout-controls .switch-opt").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("#view-layout-controls .switch-opt").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    state.viewportLayout = btn.dataset.layout;
    document.getElementById("view-filters-grid").classList.toggle("active", state.viewportLayout === "grid");
    document.getElementById("view-filters-wipe").classList.toggle("active", state.viewportLayout === "wipe");
    updateWipeImages();
  });
});

function setWipePosition(pct) {
  const clamped = Math.max(0, Math.min(100, pct));
  state.wipePercent = clamped;
  document.getElementById("wipe-slider").value = Math.round(clamped);
  document.getElementById("wipe-pct").textContent = `${Math.round(clamped)}%`;
  document.getElementById("wipe-clip").style.clipPath = `inset(0 ${100 - clamped}% 0 0)`;
  document.getElementById("wipe-divider").style.left = `${clamped}%`;
}

document.getElementById("wipe-slider").addEventListener("input", (e) => {
  setWipePosition(parseFloat(e.target.value));
});

document.getElementById("wipe-pair-select").addEventListener("change", updateWipeImages);

const wipeContainer = document.getElementById("wipe-container");
wipeContainer.addEventListener("pointerdown", (ev) => {
  ev.preventDefault();
  const updateFromPointer = (pev) => {
    const rect = wipeContainer.getBoundingClientRect();
    if (!rect.width) return;
    setWipePosition(((pev.clientX - rect.left) / rect.width) * 100);
  };
  updateFromPointer(ev);
  const stop = () => {
    window.removeEventListener("pointermove", updateFromPointer);
    window.removeEventListener("pointerup", stop);
  };
  window.addEventListener("pointermove", updateFromPointer);
  window.addEventListener("pointerup", stop);
});

function updateWipeImages() {
  const data = state.lastFilterResult;
  if (!data) return;

  const pairSelect = document.getElementById("wipe-pair-select");
  let pair = pairSelect.value || "input_alg";
  if (pair === "alg_cv" && (!data.algorithm || !data.opencv)) {
    pair = data.algorithm ? "input_alg" : "input_cv";
    pairSelect.value = pair;
  } else if (pair === "input_alg" && !data.algorithm && data.opencv) {
    pair = "input_cv";
    pairSelect.value = pair;
  } else if (pair === "input_cv" && !data.opencv && data.algorithm) {
    pair = "input_alg";
    pairSelect.value = pair;
  }

  let leftSrc = data.input.image;
  let rightSrc = data.algorithm ? data.algorithm.image : data.input.image;
  let leftLabel = t("badge_source");
  let rightLabel = "models.py";

  if (pair === "alg_cv" && data.algorithm && data.opencv) {
    leftSrc = data.algorithm.image;
    rightSrc = data.opencv.image;
    leftLabel = "models.py";
    rightLabel = "OpenCV";
  } else if (pair === "input_cv" && data.opencv) {
    leftSrc = data.input.image;
    rightSrc = data.opencv.image;
    leftLabel = t("badge_source");
    rightLabel = "OpenCV";
  }

  document.getElementById("wipe-img-left").src = leftSrc;
  document.getElementById("wipe-img-right").src = rightSrc;
  document.getElementById("wipe-badge-left").textContent = leftLabel;
  document.getElementById("wipe-badge-right").textContent = rightLabel;
  setWipePosition(state.wipePercent);
}

// ---------------- Spatial & Point Filters ----------------
async function initBench() {
  applyLanguage();
  const [opsRes, smpRes] = await Promise.all([
    fetch("/api/operations").then((r) => r.json()),
    fetch("/api/samples").then((r) => r.json()),
  ]);
  state.operations = opsRes.operations || [];
  state.samples = smpRes.samples || [];

  if (!state.operations.some((o) => o.id === state.selectedOpId) && state.operations[0]) {
    state.selectedOpId = state.operations[0].id;
  }

  renderContactSheet();
  renderCategories();
  renderOperations();
  selectOperation(state.selectedOpId, state.mode === "filters");
  if (state.mode !== "filters") {
    activateMode(state.mode);
  }
}

function renderContactSheet() {
  const sheet = document.getElementById("sample-contact-sheet");
  sheet.innerHTML = "";
  state.samples.forEach((s) => {
    const isActive = !state.uploadedFile && state.selectedSample === s.name;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.role = "option";
    btn.ariaSelected = String(isActive);
    btn.className = `contact-thumb ${isActive ? "active" : ""}`;
    btn.title = `${s.name} (${s.width}×${s.height})`;
    btn.innerHTML = `<img src="${s.url}" alt="${s.name}" width="${s.width}" height="${s.height}" loading="lazy" /><span>${s.name}</span>`;
    btn.addEventListener("click", () => {
      state.uploadedFile = null;
      state.selectedSample = s.name;
      document.getElementById("upload-notice").classList.add("hidden");
      renderContactSheet();
      runFilterPipeline();
    });
    sheet.appendChild(btn);
  });
}

function renderCategories() {
  const sel = document.getElementById("category-select");
  const rawCats = [...new Set(state.operations.map((o) => o.category))];
  const catDict = (I18N[state.lang] && I18N[state.lang].categories) || {};
  sel.innerHTML =
    `<option value="ALL">${t("all_families")}</option>` +
    rawCats.map((c) => `<option value="${c}">${catDict[c] || c}</option>`).join("");
  sel.value = state.selectedCategory;
  sel.onchange = () => {
    state.selectedCategory = sel.value;
    renderOperations();
  };
}

function renderOperations() {
  const list = document.getElementById("operation-list");
  list.innerHTML = "";
  const visible = state.operations.filter(
    (o) => state.selectedCategory === "ALL" || o.category === state.selectedCategory
  );
  document.getElementById("op-count").textContent = `${visible.length}`;

  visible.forEach((op) => {
    const isActive = op.id === state.selectedOpId;
    const primary = state.lang === "tr" ? op.tr_name : op.name;
    const secondary = state.lang === "tr" ? op.name : op.tr_name;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.role = "option";
    btn.ariaSelected = String(isActive);
    btn.className = `op-row ${isActive ? "active" : ""}`;
    btn.innerHTML = `<span class="op-row-name">${primary}</span><span class="op-row-tr">${secondary}</span>`;
    btn.addEventListener("click", () => selectOperation(op.id, true));
    list.appendChild(btn);
  });
}

function renderParamControls(op, preserveExisting = false) {
  const stack = document.getElementById("dynamic-params");
  stack.innerHTML = "";
  if (!preserveExisting) state.paramValues = {};
  const paramDict = (I18N[state.lang] && I18N[state.lang].params) || {};

  (op.params || []).forEach((p) => {
    const currentVal = preserveExisting && state.paramValues[p.key] !== undefined ? state.paramValues[p.key] : p.default;
    state.paramValues[p.key] = currentVal;
    const group = document.createElement("div");
    group.className = "control-group";
    const inputId = `param-input-${p.key}`;
    const displayLabel = paramDict[p.label] || p.label;
    group.innerHTML = `
      <div class="control-row">
        <label for="${inputId}" class="control-label">${displayLabel}</label>
        <span class="num-meta">${currentVal}</span>
      </div>
      <input type="range" id="${inputId}" name="${p.key}" min="${p.min}" max="${p.max}" step="${p.step}" value="${currentVal}" />
    `;
    const slider = group.querySelector("input");
    const readout = group.querySelector("span");
    slider.addEventListener("input", () => {
      const val = p.type === "int" ? parseInt(slider.value, 10) : parseFloat(slider.value);
      state.paramValues[p.key] = val;
      readout.textContent = String(val);
    });
    slider.addEventListener("change", () => runFilterPipeline());
    stack.appendChild(group);
  });
}

function selectOperation(opId, shouldExecute = false) {
  state.selectedOpId = opId;
  const op = state.operations.find((o) => o.id === opId);
  if (!op) return;

  renderOperations();
  document.getElementById("formula-readout").textContent = op.formula;
  renderParamControls(op, false);
  syncUrl();
  loadSourceInspector(opId);

  if (shouldExecute) {
    runFilterPipeline();
  }
}

document.getElementById("filter-file-input").addEventListener("change", (e) => {
  const f = e.target.files[0];
  if (!f) return;
  state.uploadedFile = f;
  document.getElementById("upload-filename").textContent = f.name;
  document.getElementById("upload-notice").classList.remove("hidden");
  renderContactSheet();
  runFilterPipeline();
});

document.getElementById("clear-upload-btn").addEventListener("click", () => {
  state.uploadedFile = null;
  document.getElementById("filter-file-input").value = "";
  document.getElementById("upload-notice").classList.add("hidden");
  renderContactSheet();
  runFilterPipeline();
});

document.querySelectorAll("#engine-switch .switch-opt").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("#engine-switch .switch-opt").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    state.engine = btn.dataset.engine;
    runFilterPipeline();
  });
});

const maxDimInput = document.getElementById("max-dim-range");
maxDimInput.addEventListener("input", () => {
  state.maxDim = parseInt(maxDimInput.value, 10);
  document.getElementById("max-dim-val").textContent = `${state.maxDim}\u00A0px`;
});
maxDimInput.addEventListener("change", () => runFilterPipeline());

document.getElementById("run-filter-btn").addEventListener("click", () => runFilterPipeline());

async function runFilterPipeline() {
  const op = state.operations.find((o) => o.id === state.selectedOpId);
  if (!op) return;

  setStatus(true, t("computing"));
  const fd = new FormData();
  fd.append("operation", state.selectedOpId);
  fd.append("engine", state.engine);
  fd.append("params", JSON.stringify(state.paramValues));
  fd.append("max_dim", String(state.maxDim));
  if (state.uploadedFile) fd.append("file", state.uploadedFile);
  else fd.append("sample_name", state.selectedSample);

  try {
    const res = await fetch("/api/process", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Unable to process specimen.");

    state.lastFilterResult = data;
    updateStageHeaderForOp(op);

    document.getElementById("img-filter-input").src = data.input.image;
    document.getElementById("input-dims").textContent = `${data.input.width} × ${data.input.height}`;

    const algPane = document.getElementById("pane-filter-alg");
    const cvPane = document.getElementById("pane-filter-cv");
    const grid = document.getElementById("view-filters-grid");

    algPane.classList.toggle("hidden", !data.algorithm);
    cvPane.classList.toggle("hidden", !data.opencv);
    grid.classList.toggle("cols-3", Boolean(data.algorithm && data.opencv));
    grid.classList.toggle("cols-2", !(data.algorithm && data.opencv));

    if (data.algorithm) {
      document.getElementById("img-filter-alg").src = data.algorithm.image;
      document.getElementById("dl-alg").href = data.algorithm.image;
      document.getElementById("alg-dims").textContent = `${data.algorithm.width}×${data.algorithm.height}`;
      document.getElementById("metric-alg").textContent = `${data.algorithm.elapsed_ms}\u00A0ms`;
    } else {
      document.getElementById("metric-alg").textContent = "—";
    }

    if (data.opencv) {
      document.getElementById("img-filter-cv").src = data.opencv.image;
      document.getElementById("dl-cv").href = data.opencv.image;
      document.getElementById("cv-dims").textContent = `${data.opencv.width}×${data.opencv.height}`;
      document.getElementById("metric-cv").textContent = `${data.opencv.elapsed_ms}\u00A0ms`;
    } else {
      document.getElementById("metric-cv").textContent = "—";
    }

    document.getElementById("metric-extra-key").textContent = t("cpp_factor");
    if (data.algorithm && data.opencv && data.opencv.elapsed_ms > 0) {
      const ratio = (data.algorithm.elapsed_ms / Math.max(0.05, data.opencv.elapsed_ms)).toFixed(1);
      document.getElementById("metric-extra").textContent = `${ratio}×`;
    } else {
      document.getElementById("metric-extra").textContent = "—";
    }

    updateWipeImages();
  } catch (err) {
    alert(err.message);
  } finally {
    setStatus(false);
  }
}

// ---------------- Perspective Homography ----------------
function renderPerspectiveCoords() {
  const wrap = document.getElementById("persp-coords-rows");
  wrap.innerHTML = "";
  for (let i = 0; i < 4; i++) {
    const row = document.createElement("div");
    row.className = "coord-row";
    row.innerHTML = `
      <span class="num-meta">${i + 1}</span>
      <div class="coord-pair">
        <input type="number" aria-label="Source x${i + 1}" data-kind="src" data-idx="${i}" data-axis="0" value="${Math.round(state.srcPts[i][0])}" />
        <input type="number" aria-label="Source y${i + 1}" data-kind="src" data-idx="${i}" data-axis="1" value="${Math.round(state.srcPts[i][1])}" />
      </div>
      <div class="coord-pair">
        <input type="number" aria-label="Target X${i + 1}" data-kind="dst" data-idx="${i}" data-axis="0" value="${Math.round(state.dstPts[i][0])}" />
        <input type="number" aria-label="Target Y${i + 1}" data-kind="dst" data-idx="${i}" data-axis="1" value="${Math.round(state.dstPts[i][1])}" />
      </div>
    `;
    row.querySelectorAll("input").forEach((inp) => {
      inp.addEventListener("input", () => {
        const idx = parseInt(inp.dataset.idx, 10);
        const axis = parseInt(inp.dataset.axis, 10);
        const val = parseFloat(inp.value) || 0;
        if (inp.dataset.kind === "src") state.srcPts[idx][axis] = val;
        else state.dstPts[idx][axis] = val;
        drawPerspectiveOverlay();
      });
    });
    wrap.appendChild(row);
  }
}

function drawPerspectiveOverlay() {
  const svg = document.getElementById("persp-svg");
  svg.setAttribute("viewBox", `0 0 ${state.perspWidth} ${state.perspHeight}`);
  const srcPoly = state.srcPts.map((p) => `${p[0]},${p[1]}`).join(" ");
  const dstPoly = state.dstPts.map((p) => `${p[0]},${p[1]}`).join(" ");

  let markup = `
    <polygon points="${dstPoly}" fill="rgba(122,168,159,0.08)" stroke="#7aa89f" stroke-width="1.8" stroke-dasharray="5 4" />
    <polygon points="${srcPoly}" fill="rgba(229,169,60,0.14)" stroke="#e5a93c" stroke-width="2.2" />
  `;
  state.srcPts.forEach((p, idx) => {
    markup += `
      <g class="corner-handle" data-idx="${idx}" style="cursor:grab;">
        <circle cx="${p[0]}" cy="${p[1]}" r="11" fill="#171715" stroke="#e5a93c" stroke-width="2.5" />
        <text x="${p[0]}" y="${p[1] + 3.5}" text-anchor="middle" fill="#ecece8" font-size="10" font-family="IBM Plex Mono" font-weight="600">${idx + 1}</text>
      </g>
    `;
  });
  svg.innerHTML = markup;

  svg.querySelectorAll(".corner-handle").forEach((handle) => {
    handle.addEventListener("pointerdown", (ev) => {
      ev.preventDefault();
      const idx = parseInt(handle.dataset.idx, 10);
      const onMove = (mev) => {
        const rect = svg.getBoundingClientRect();
        if (!rect.width || !rect.height) return;
        const x = Math.max(0, Math.min(state.perspWidth, ((mev.clientX - rect.left) / rect.width) * state.perspWidth));
        const y = Math.max(0, Math.min(state.perspHeight, ((mev.clientY - rect.top) / rect.height) * state.perspHeight));
        state.srcPts[idx] = [Math.round(x), Math.round(y)];
        renderPerspectiveCoords();
        drawPerspectiveOverlay();
      };
      const onUp = () => {
        window.removeEventListener("pointermove", onMove);
        window.removeEventListener("pointerup", onUp);
      };
      window.addEventListener("pointermove", onMove);
      window.addEventListener("pointerup", onUp);
    });
  });
}

function loadPerspectivePreset() {
  state.perspFile = null;
  state.perspSample = "plaka.png";
  state.perspWidth = 800;
  state.perspHeight = 600;
  state.srcPts = [
    [132, 204],
    [608, 208],
    [602, 360],
    [122, 316],
  ];
  state.dstPts = [
    [120, 200],
    [620, 200],
    [620, 350],
    [120, 350],
  ];
  const img = document.getElementById("img-persp-source");
  img.onload = () => {
    document.getElementById("persp-dims").textContent = `${state.perspWidth} × ${state.perspHeight}`;
    renderPerspectiveCoords();
    drawPerspectiveOverlay();
  };
  img.src = "/api/samples/plaka.png";
  runPerspectiveSolve();
}

document.getElementById("preset-plate-btn").addEventListener("click", loadPerspectivePreset);

document.getElementById("persp-file-input").addEventListener("change", (e) => {
  const f = e.target.files[0];
  if (!f) return;
  state.perspFile = f;
  const img = document.getElementById("img-persp-source");
  img.onload = () => {
    const scale = Math.min(1, 800 / Math.max(img.naturalWidth, img.naturalHeight));
    state.perspWidth = Math.round(img.naturalWidth * scale);
    state.perspHeight = Math.round(img.naturalHeight * scale);
    const px = Math.round(state.perspWidth * 0.16);
    const py = Math.round(state.perspHeight * 0.2);
    state.srcPts = [
      [px, py],
      [state.perspWidth - px, py],
      [state.perspWidth - px, state.perspHeight - py],
      [px, state.perspHeight - py],
    ];
    state.dstPts = JSON.parse(JSON.stringify(state.srcPts));
    document.getElementById("persp-dims").textContent = `${state.perspWidth} × ${state.perspHeight}`;
    renderPerspectiveCoords();
    drawPerspectiveOverlay();
  };
  img.src = URL.createObjectURL(f);
});

document.getElementById("run-persp-btn").addEventListener("click", runPerspectiveSolve);

async function runPerspectiveSolve() {
  setStatus(true, t("computing"));
  const fd = new FormData();
  fd.append("src_points", JSON.stringify(state.srcPts));
  fd.append("dst_points", JSON.stringify(state.dstPts));
  fd.append("engine", "both");
  if (state.perspFile) fd.append("file", state.perspFile);
  else fd.append("sample_name", state.perspSample);

  try {
    const res = await fetch("/api/perspective", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Homography solve failed.");

    document.getElementById("homography-matrix").textContent = data.homography
      .map((row) => `[ ${row.map((v) => String(v).padStart(9, " ")).join(", ")} ]`)
      .join("\n");

    if (data.algorithm) {
      document.getElementById("img-persp-alg").src = data.algorithm.image;
      document.getElementById("persp-alg-ms").textContent = `${data.algorithm.elapsed_ms}\u00A0ms`;
      document.getElementById("metric-alg").textContent = `${data.algorithm.elapsed_ms}\u00A0ms`;
    }
    if (data.opencv) {
      document.getElementById("img-persp-cv").src = data.opencv.image;
      document.getElementById("persp-cv-ms").textContent = `${data.opencv.elapsed_ms}\u00A0ms`;
      document.getElementById("metric-cv").textContent = `${data.opencv.elapsed_ms}\u00A0ms`;
    }
    document.getElementById("metric-extra-key").textContent = t("system_key");
    document.getElementById("metric-extra").textContent = "8×8 rank";
  } catch (err) {
    alert(err.message);
  } finally {
    setStatus(false);
  }
}

// ---------------- Template Search ----------------
document.querySelectorAll(".preset-item").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".preset-item").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    state.searchSceneFile = null;
    state.searchTplFile = null;
    state.searchSceneSample = btn.dataset.scene;
    state.searchTplSample = btn.dataset.tpl;
    state.searchThreshold = parseFloat(btn.dataset.thr);
    document.getElementById("search-thr-range").value = state.searchThreshold;
    document.getElementById("search-thr-val").textContent = state.searchThreshold.toFixed(2);
    runVisualSearch();
  });
});

document.getElementById("search-thr-range").addEventListener("input", (e) => {
  state.searchThreshold = parseFloat(e.target.value);
  document.getElementById("search-thr-val").textContent = state.searchThreshold.toFixed(2);
});
document.getElementById("search-thr-range").addEventListener("change", runVisualSearch);

document.getElementById("search-scene-file").addEventListener("change", (e) => {
  if (e.target.files[0]) {
    state.searchSceneFile = e.target.files[0];
    document.querySelectorAll(".preset-item").forEach((b) => b.classList.remove("active"));
  }
});
document.getElementById("search-tpl-file").addEventListener("change", (e) => {
  if (e.target.files[0]) {
    state.searchTplFile = e.target.files[0];
    document.querySelectorAll(".preset-item").forEach((b) => b.classList.remove("active"));
  }
});

document.getElementById("run-search-btn").addEventListener("click", runVisualSearch);

async function runVisualSearch() {
  setStatus(true, t("computing"));
  const fd = new FormData();
  fd.append("threshold", String(state.searchThreshold));
  if (state.searchSceneFile) fd.append("scene_file", state.searchSceneFile);
  else fd.append("sample_scene", state.searchSceneSample);

  if (state.searchTplFile) fd.append("template_file", state.searchTplFile);
  else fd.append("sample_template", state.searchTplSample);

  try {
    const res = await fetch("/api/search", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Template search failed.");

    document.getElementById("img-search-tpl").src = data.template.image;
    document.getElementById("tpl-dims").textContent = `${data.template.width} × ${data.template.height}`;

    document.getElementById("img-search-alg").src = data.algorithm_heatmap.image;
    document.getElementById("img-search-cv").src = data.opencv_detection.image;

    document.getElementById("metric-alg").textContent = `${data.algorithm_heatmap.elapsed_ms}\u00A0ms`;
    document.getElementById("metric-cv").textContent = `${data.opencv_detection.elapsed_ms}\u00A0ms`;
    document.getElementById("metric-extra-key").textContent = t("detections_key");
    document.getElementById("metric-extra").textContent = `${data.opencv_detection.matches_found} (${data.opencv_detection.peak_score})`;
    document.getElementById("search-peak-label").textContent = `${data.opencv_detection.matches_found} ${t("matches_word")} · ${data.opencv_detection.peak_score}`;
  } catch (err) {
    alert(err.message);
  } finally {
    setStatus(false);
  }
}

initBench();
