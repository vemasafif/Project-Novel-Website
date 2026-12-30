const state = {
  books: [],
  categories: [],
  page: "home",
  category: "all",
  query: "",
  sort: "popular",
  activeBook: null,
  activeChapters: [],
  chapterIndex: 0,
  readerFontSize: 18,
  readerTheme: "paper",
  profileName: "",
};

const coverIllustrations = {
  sky: '<svg viewBox="0 0 300 210"><path fill="#fff5db" opacity=".8" d="M0 125 46 94l31 20 52-55 43 47 35-27 93 47v84H0Z"/><path fill="#605882" d="M0 157h34v-34h35v34h16v-57h40v57h20v-28h29v28h18V89h45v68h18v-43h45v96H0Z"/><path stroke="#fff1d2" stroke-width="3" d="M45 137v13m52-37v11m94 2v13m59-18v15"/><path stroke="#3b3761" stroke-width="3" d="M36 157v-55m-8 9 8-20 8 20m206 46v-61m-8 10 8-19 8 19"/></svg>',
  night: '<svg viewBox="0 0 300 210"><path fill="#fff0bc" d="M223 27a32 32 0 1 0 25 52 35 35 0 0 1-25-52Z"/><g fill="#fff" opacity=".8"><circle cx="74" cy="50" r="2"/><circle cx="119" cy="78" r="2"/><circle cx="182" cy="45" r="2"/><path d="m88 31 2 7 7 2-7 2-2 7-2-7-7-2 7-2Zm123 39 2 6 6 2-6 2-2 6-2-6-6-2 6-2Z"/></g><path fill="#122d50" d="m0 155 53-47 34 31 47-66 44 61 48-38 74 61v53H0Z"/><path fill="#091b38" d="m0 174 60-33 42 21 55-42 53 35 45-18 45 24v51H0Z"/><path fill="#172b42" d="M130 178q20-43 40 0v26h-40Zm25-19q15-24 30 0v19h-30Z"/></svg>',
  sunset: '<svg viewBox="0 0 300 210"><circle cx="150" cy="95" r="52" fill="#ffe5a0" opacity=".85"/><path fill="#bb5f7e" d="M0 133q53-27 101 0t99 0q51-27 100 0v77H0Z"/><path fill="#563d65" d="M0 166q70-26 135 0t165 0v44H0Z"/><path fill="#382943" d="M94 156q9-22 19 0v31H94Zm77-9q10-24 20 0v40h-20Zm-23 13q8-14 16 0v25h-16Z"/><circle cx="108" cy="146" r="8" fill="#382943"/><circle cx="181" cy="136" r="8" fill="#382943"/></svg>',
  garden: '<svg viewBox="0 0 300 210"><path fill="#f3a7a5" d="M66 144c-18-15-9-33 8-24 1-21 25-22 25-1 18-11 30 6 13 22l-23 18Z"/><circle cx="90" cy="143" r="9" fill="#ffd975"/><path stroke="#518466" stroke-width="5" d="M91 158v48m-1-24-19-12m18 2 20-16"/><path fill="#e1a777" d="M211 204V94h25v110m-41-109h57v11h-57Zm7-11 22-33 22 33Z"/><path fill="#7f6a97" d="M0 180q58-23 112 0t107 0q45-18 81 0v30H0Z"/><g fill="#f6c885"><circle cx="44" cy="156" r="10"/><circle cx="262" cy="145" r="12"/><circle cx="152" cy="178" r="9"/></g><g stroke="#618b67" stroke-width="4"><path d="M43 165v32m219-40v38m-109-17v18"/></g></svg>',
  mystery: '<svg viewBox="0 0 300 210"><path fill="#172342" d="M50 204V79q0-61 100-61t100 61v125Z"/><path fill="#8294b0" d="M72 204V84q0-48 78-48t78 48v120Z"/><path fill="#273957" d="M92 204V91q0-34 58-34t58 34v113Z"/><path stroke="#d4d7e4" stroke-width="4" d="M150 59v145M94 114h112"/><path fill="#f4d28c" d="M0 204q40-39 80 0m140 0q40-39 80 0"/><circle cx="150" cy="124" r="6" fill="#f4d28c"/><path stroke="#e9b579" stroke-width="3" d="M0 92h34m232-12h34M34 59V33m232 28V37"/></svg>',
  island: '<svg viewBox="0 0 300 210"><path fill="#f8db99" d="M55 151q22-71 83-75 61 4 91 75Z"/><path fill="#427e70" d="M94 119q22-83 43-91 22 7 27 94Z"/><path fill="#65a77d" d="M118 106q-4-48 18-78 20 30 18 77Z"/><path fill="#fff" opacity=".7" d="M0 160q27-10 54 0t54 0q27-10 54 0t54 0q27-10 84 0v15H0Zm0 29q27-10 54 0t54 0q27-10 54 0t54 0q27-10 84 0v11H0Z"/><path fill="#674c59" d="m187 143 53 36h-83Z"/><path fill="#fff4d8" d="M208 137v41h-3v-41Z"/></svg>',
  coffee: '<svg viewBox="0 0 300 210"><path fill="#493846" d="M0 151h300v59H0Z"/><path fill="#e6c6a4" d="M83 106h118v66q0 17-17 17h-84q-17 0-17-17Z"/><path fill="#fff0da" d="M96 115h92v47H96Z"/><path fill="#d59c71" d="M201 121h24q28 0 19 30-7 19-43 15v-12q28 6 29-10 2-12-29-10Z"/><path fill="none" stroke="#fff2dc" stroke-width="6" stroke-linecap="round" d="M120 91q-12-18 2-30m24 30q-12-18 2-30m22 30q-12-18 2-30"/><circle cx="51" cy="135" r="18" fill="#d5aa64"/><path fill="#6c8c69" d="M44 120q-8-27 12-36 14 20-3 39Z"/></svg>',
  rain: '<svg viewBox="0 0 300 210"><path fill="#e6edf6" d="M79 105q-3-31 31-37 16-45 63-24 31 10 28 41 39-2 37 31-2 26-35 26H102q-37 0-36-24 1-9 13-13Z"/><path stroke="#e5f2ff" stroke-width="7" stroke-linecap="round" d="m93 160-11 25m50-25-11 25m51-25-11 25m51-25-11 25"/><path fill="#43567a" d="M0 195q55-29 107 0t101 0q45-22 92 0v15H0Z"/><path fill="#ffc987" d="M230 77a23 23 0 1 0 18 38 25 25 0 0 1-18-38Z"/></svg>',
  dawn: '<svg viewBox="0 0 300 210"><path fill="#ffe4ae" d="M93 153a57 57 0 0 1 114 0Z"/><path stroke="#fff0cb" stroke-width="4" d="M150 62V43m-57 43-14-14m128 14 14-14M73 122H52m196 0h-21"/><path fill="#8a6c85" d="M0 155q47-31 95 0t94 0q55-31 111 0v55H0Z"/><path fill="#3c496c" d="M0 181q57-20 115 0t105 0q44-17 80 0v29H0Z"/><path fill="#f9d99d" d="M38 129h33v26H38zm189-14h28v40h-28z"/></svg>',
  compass: '<svg viewBox="0 0 300 210"><path fill="#e5cf9f" d="m151 31 50 91-50 67-51-67Z"/><path fill="#bb7759" d="m151 31 3 82-54 9Zm50 91-47-9-3 76Z"/><circle cx="151" cy="122" r="17" fill="#f8e9be"/><circle cx="151" cy="122" r="6" fill="#674d56"/><path fill="#537b5b" d="M0 177q46-34 92 0t94 0q57-32 114 0v33H0Z"/></svg>',
  tea: '<svg viewBox="0 0 300 210"><path fill="#859f79" d="M0 151q74-58 150 0t150 0v59H0Z"/><path fill="#597c66" d="M0 175q75-61 150 0t150 0v35H0Z"/><path fill="#c6a673" d="M0 197q75-54 150 0t150 0v13H0Z"/><path fill="none" stroke="#edf0d0" stroke-width="3" d="M22 170q55-42 112 0t112 0m-197 28q55-42 112 0t112 0"/><path fill="#f3ead4" d="M217 76q27-25 46 0-14 38-42 25-14-11-4-25Z"/><path stroke="#e9e1ca" stroke-width="3" d="M238 93v38"/></svg>',
  classic: '<svg viewBox="0 0 300 210"><path fill="#e4c59d" d="M67 203V94h166v109Z"/><path fill="#9d6857" d="M48 99 150 34l102 65Z"/><path fill="#f0ddbd" d="M82 104h136v11H82Z"/><path fill="#6e7774" d="M91 132h27v36H91zm46 0h27v36h-27zm46 0h27v36h-27z"/><path fill="#465a59" d="M133 174h34v36h-34Z"/><path stroke="#f4dfb6" stroke-width="3" d="M0 205h300M52 203V90m196 113V90"/><circle cx="221" cy="55" r="14" fill="#f9e7b5"/></svg>',
};

const icons = {
  book: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7v14M12 7C9 4.5 6 4 3 5v14c3-1 6-.5 9 2m0-14c3-2.5 6-3 9-2v14c-3-1-6-.5-9 2"/></svg>',
  download: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2v10m-4-4 4 4 4-4M3 14v3h14v-3"/></svg>',
  bookmark: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3.5A1.5 1.5 0 0 1 6.5 2h7A1.5 1.5 0 0 1 15 3.5V18l-5-3.4L5 18V3.5Z"/></svg>',
};

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

async function api(path, options = {}) {
  const response = await fetch(path, {
    ...options,
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
  });
  if (!response.headers.get("content-type")?.includes("application/json")) {
    throw new Error(`Server mengirim respons non-JSON (HTTP ${response.status}). Periksa konfigurasi API Vercel.`);
  }
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || "Permintaan tidak berhasil.");
  return result;
}

function toast(message, error = false) {
  const node = document.createElement("div");
  node.className = `toast${error ? " error" : ""}`;
  node.textContent = message;
  $("#toast-region").append(node);
  window.setTimeout(() => node.remove(), 3300);
}

function setProfileOpen(open) {
  $("#profile-area").classList.toggle("open", open);
  $("#profile-button").setAttribute("aria-expanded", String(open));
}

function renderProfileGreeting() {
  const name = state.profileName || "Pembaca";
  $("#profile-name-display").textContent = `${name}!`;
  $("#profile-popover-title").textContent = `Hai, ${name}!`;
  $("#profile-name").value = state.profileName;
}

function loadProfile() {
  try {
    state.profileName = window.localStorage.getItem("literasi-kita-profile-name")?.trim().slice(0, 40) || "";
  } catch (error) {
    toast("Nama profil tidak dapat dimuat dari penyimpanan browser.", true);
  }
  renderProfileGreeting();
}

function saveProfile(event) {
  event.preventDefault();
  const name = $("#profile-name").value.trim();
  if (!name) {
    toast("Masukkan nama panggilan terlebih dahulu.", true);
    $("#profile-name").focus();
    return;
  }
  try {
    window.localStorage.setItem("literasi-kita-profile-name", name);
  } catch (error) {
    toast("Nama profil gagal disimpan di browser ini.", true);
    return;
  }
  state.profileName = name;
  renderProfileGreeting();
  toast(`Profil tersimpan. Selamat datang, ${name}!`);
}

function setPage(page, options = {}) {
  state.page = page;
  $$(".page-section").forEach((section) => section.classList.toggle("active", section.id === `${page}-page`));
  $$(".nav-link").forEach((button) => button.classList.toggle("active", button.dataset.page === page));
  $("#sidebar").classList.remove("open");
  if (page === "catalog") renderCatalog();
  if (page === "shelf") renderCollection("shelf");
  if (page === "history") renderCollection("history");
  if (page === "profile") $("#profile-name").value = state.profileName;
  if (page === "add") populateCategoryOptions();
  if (!options.keepScroll) window.scrollTo({ top: 0, behavior: "smooth" });
}

function createCover(book, compact = false) {
  const cover = document.createElement("div");
  cover.className = "cover-art";
  cover.dataset.cover = book.cover;
  cover.setAttribute("role", "img");
  cover.setAttribute("aria-label", `Sampul novel ${book.title}`);
  const illustration = document.createElement("span");
  illustration.className = "cover-illustration";
  illustration.setAttribute("aria-hidden", "true");
  illustration.innerHTML = coverIllustrations[book.cover] || coverIllustrations.classic;
  const title = document.createElement("span");
  title.className = "cover-title";
  title.textContent = book.title.replace(/\s+di\s+/i, " di\n").replace(/\s+untuk\s+/i, " untuk\n");
  cover.append(illustration, title);
  if (!compact) cover.addEventListener("click", () => openReader(book));
  return cover;
}

function createBookCard(book, compact = false) {
  const card = document.createElement("article");
  card.className = `book-card${compact ? " compact-card" : ""}`;
  const cover = createCover(book, compact);
  const save = document.createElement("button");
  save.className = `save-button cover-save${book.saved ? " saved" : ""}`;
  save.innerHTML = `${icons.bookmark}<span class="sr-only">${book.saved ? "Hapus dari rak" : "Simpan ke rak"}</span>`;
  save.setAttribute("aria-label", book.saved ? "Hapus dari rak" : "Simpan ke rak");
  save.title = book.saved ? "Hapus dari rak" : "Simpan ke rak";
  save.addEventListener("click", (event) => {
    event.stopPropagation();
    toggleShelf(book, save);
  });
  cover.append(save);
  card.append(cover);

  const info = document.createElement("div");
  info.className = "book-info";
  const title = document.createElement("button");
  title.className = "book-title";
  title.textContent = book.title;
  title.addEventListener("click", () => openReader(book));
  const author = document.createElement("p");
  author.className = "book-author";
  author.textContent = book.author;
  const meta = document.createElement("div");
  meta.className = "book-meta";
  const category = document.createElement("span");
  category.textContent = book.category_name;
  const rating = document.createElement("span");
  rating.className = "rating";
  rating.textContent = `★ ${Math.min(5, (4.1 + book.popularity / 120).toFixed(1))}`;
  meta.append(category, rating);
  info.append(title, author, meta);

  const actions = document.createElement("div");
  actions.className = "book-actions";
  const read = document.createElement("button");
  read.className = "read-button";
  read.innerHTML = `${icons.book}<span>Baca</span>`;
  read.addEventListener("click", () => openReader(book));
  const download = document.createElement("button");
  download.className = "download-button";
  download.innerHTML = `${icons.download}<span>Unduh</span>`;
  download.setAttribute("aria-label", `Unduh novel lengkap ${book.title}`);
  download.addEventListener("click", () => downloadNovel(book));
  actions.append(read, download);
  card.append(info, actions);
  return card;
}

function renderBooks(container, books, emptyTitle, emptyText, compact = false) {
  container.replaceChildren();
  if (!books.length) {
    const empty = document.createElement("div");
    empty.className = "empty-state";
    const text = document.createElement("div");
    const title = document.createElement("strong");
    title.textContent = emptyTitle;
    const description = document.createElement("p");
    description.textContent = emptyText;
    text.append(title, description);
    empty.append(text);
    container.append(empty);
    return;
  }
  books.forEach((book) => container.append(createBookCard(book, compact)));
}

function renderHome() {
  renderBooks($("#recommendation-grid"), state.books.slice(0, 4), "Belum ada rekomendasi", "Coba muat ulang halaman untuk melihat koleksi.", false);
  renderBooks($("#popular-grid"), [...state.books].sort((a, b) => b.popularity - a.popularity).slice(4, 8), "Belum ada novel", "Tambahkan novel untuk melihat pilihan populer.", true);
  renderCategories($("#category-grid"), false);
  updateShelfCount();
}

function renderCategories(container, includeAll) {
  container.replaceChildren();
  const categories = includeAll ? [{ id: "all", name: "Semua", icon: "✦" }, ...state.categories] : state.categories;
  categories.forEach((category) => {
    const button = document.createElement("button");
    button.className = `category-chip${state.category === category.id ? " active" : ""}`;
    const icon = document.createElement("span");
    icon.className = "category-icon";
    icon.textContent = category.icon;
    const copy = document.createElement("span");
    const name = document.createElement("strong");
    name.textContent = category.name;
    const count = document.createElement("small");
    const amount = category.id === "all" ? state.books.length : state.books.filter((book) => book.category === category.id).length;
    count.textContent = `${amount} novel`;
    copy.append(name, count);
    button.append(icon, copy);
    button.addEventListener("click", () => {
      state.category = category.id;
      state.page = "catalog";
      setPage("catalog");
    });
    container.append(button);
  });
}

function renderFilters() {
  const filters = $("#filter-row");
  filters.replaceChildren();
  [{ id: "all", name: "Semua novel" }, ...state.categories].forEach((category) => {
    const button = document.createElement("button");
    button.className = `filter-chip${state.category === category.id ? " active" : ""}`;
    button.textContent = category.name;
    button.addEventListener("click", () => {
      state.category = category.id;
      renderCatalog();
    });
    filters.append(button);
  });
}

async function renderCatalog() {
  renderFilters();
  $("#sort-select").value = state.sort;
  try {
    const params = new URLSearchParams({ category: state.category, q: state.query, sort: state.sort });
    const books = await api(`/api/books?${params}`);
    $("#catalog-summary").textContent = `${books.length} novel ditemukan${state.query ? ` untuk “${state.query}”` : ""}`;
    renderBooks($("#catalog-grid"), books, "Novel tidak ditemukan", "Coba kata kunci atau kategori lain.");
  } catch (error) {
    $("#catalog-summary").textContent = "";
    renderBooks($("#catalog-grid"), [], "Katalog tidak dapat dimuat", error.message);
    toast(error.message, true);
  }
}

async function renderCollection(kind) {
  const grid = $(`#${kind}-grid`);
  try {
    const books = await api(`/api/${kind}`);
    renderBooks(
      grid,
      books,
      kind === "shelf" ? "Rakmu masih kosong" : "Belum ada riwayat membaca",
      kind === "shelf" ? "Tekan ikon simpan pada novel yang ingin kamu baca nanti." : "Mulai membaca sebuah novel, lalu ceritanya akan muncul di sini.",
    );
    if (kind === "shelf") updateShelfCount(books.length);
  } catch (error) {
    renderBooks(grid, [], "Data tidak dapat dimuat", error.message);
    toast(error.message, true);
  }
}

async function toggleShelf(book, button) {
  try {
    const response = await api(`/api/shelf/${book.id}`, {
      method: "POST",
      body: JSON.stringify({ saved: !book.saved }),
    });
    book.saved = response.saved;
    button.classList.toggle("saved", response.saved);
    button.setAttribute("aria-label", response.saved ? "Hapus dari rak" : "Simpan ke rak");
    button.title = response.saved ? "Hapus dari rak" : "Simpan ke rak";
    button.querySelector(".sr-only").textContent = response.saved ? "Hapus dari rak" : "Simpan ke rak";
    $$(".cover-save").forEach((saveButton) => {
      const cardTitle = $(".book-title", saveButton.closest(".book-card"))?.textContent;
      if (cardTitle === book.title) {
        saveButton.classList.toggle("saved", response.saved);
        saveButton.setAttribute("aria-label", response.saved ? "Hapus dari rak" : "Simpan ke rak");
        saveButton.title = response.saved ? "Hapus dari rak" : "Simpan ke rak";
        saveButton.querySelector(".sr-only").textContent = response.saved ? "Hapus dari rak" : "Simpan ke rak";
      }
    });
    toast(response.saved ? "Novel disimpan ke Rak Saya." : "Novel dihapus dari Rak Saya.");
    await updateShelfCount();
    if (state.page === "shelf") renderCollection("shelf");
  } catch (error) {
    toast(error.message, true);
  }
}

async function updateShelfCount(count) {
  try {
    const books = typeof count === "number" ? null : await api("/api/shelf");
    $("#shelf-count").textContent = typeof count === "number" ? count : books.length;
  } catch (error) {
    toast(error.message, true);
  }
}

async function openReader(book) {
  state.activeBook = book;
  state.activeChapters = [];
  state.chapterIndex = 0;
  const reader = $("#reader-dialog");
  reader.dataset.readerTheme = state.readerTheme;
  reader.style.setProperty("--reader-font-size", `${state.readerFontSize}px`);
  $("#reader-theme-toggle").setAttribute("aria-pressed", String(state.readerTheme === "night"));
  $("#reader-theme-toggle").textContent = state.readerTheme === "night" ? "Mode terang" : "Mode malam";
  $("#reader-cover").replaceChildren(createCover(book, true));
  $("#reader-category").textContent = book.category_name;
  $("#reader-title").textContent = book.title;
  $("#reader-byline").textContent = `${book.author} · ${book.year} · ${book.chapters_count || 0} bab`;
  $("#reader-description").textContent = book.description;
  $("#chapter-progress").textContent = "Memuat naskah…";
  $("#chapter-title").textContent = "";
  $("#chapter-body").textContent = "";
  $("#chapter-reading-time").textContent = "";
  $("#chapter-select").replaceChildren();
  $(".reading-progress").setAttribute("aria-valuenow", "0");
  $("#reading-progress-fill").style.width = "0%";
  $("#reader-dialog").showModal();
  $("#previous-chapter").disabled = true;
  $("#next-chapter").disabled = true;
  try {
    const chapters = await api(`/api/books/${encodeURIComponent(book.slug)}/chapters`);
    if (state.activeBook?.slug !== book.slug) return;
    state.activeChapters = chapters;
    $("#chapter-select").replaceChildren(
      ...chapters.map((chapter, index) => new Option(`Bab ${index + 1}: ${chapter.title}`, index)),
    );
    renderChapter();
  } catch (error) {
    if (state.activeBook?.slug !== book.slug) return;
    $("#chapter-progress").textContent = "Naskah tidak tersedia";
    $("#chapter-body").textContent = error.message;
    toast(error.message, true);
  }
}

function renderChapter() {
  const chapter = state.activeChapters[state.chapterIndex];
  if (!chapter) return;
  $("#chapter-progress").textContent = `Bab ${state.chapterIndex + 1} dari ${state.activeChapters.length}`;
  $("#chapter-select").value = String(state.chapterIndex);
  $("#chapter-title").textContent = chapter.title;
  $("#chapter-body").textContent = chapter.content;
  const wordCount = chapter.content.trim().split(/\s+/).filter(Boolean).length;
  const minutes = Math.max(1, Math.ceil(wordCount / 200));
  $("#chapter-reading-time").textContent = `${wordCount} kata · sekitar ${minutes} menit membaca`;
  $("#previous-chapter").disabled = state.chapterIndex === 0;
  $("#next-chapter").disabled = state.chapterIndex === state.activeChapters.length - 1;
  $("#reader-dialog").scrollTop = 0;
  $(".reader-content").scrollTop = 0;
  updateReadingProgress();
}

function updateReadingProgress() {
  if (!state.activeChapters.length) return;
  const content = $(".reader-content");
  const chapterBody = $("#chapter-body");
  const bodyTop = chapterBody.getBoundingClientRect().top - content.getBoundingClientRect().top + content.scrollTop;
  const visibleBottom = content.scrollTop + content.clientHeight;
  const chapterProgress = Math.min(1, Math.max(0, (visibleBottom - bodyTop) / Math.max(1, chapterBody.scrollHeight)));
  const progress = Math.round(((state.chapterIndex + chapterProgress) / state.activeChapters.length) * 100);
  $(".reading-progress").setAttribute("aria-valuenow", String(progress));
  $("#reading-progress-fill").style.width = `${progress}%`;
}

function moveChapter(direction) {
  const nextIndex = state.chapterIndex + direction;
  if (nextIndex < 0 || nextIndex >= state.activeChapters.length) return;
  state.chapterIndex = nextIndex;
  renderChapter();
}

async function recordReading() {
  const book = state.activeBook;
  if (!book) return;
  try {
    await api(`/api/history/${book.id}`, { method: "POST", body: "{}" });
    $("#reader-dialog").close();
    toast("Novel ditambahkan ke riwayat bacamu.");
    if (state.page === "history") renderCollection("history");
  } catch (error) {
    toast(error.message, true);
  }
}

async function downloadNovel(book = state.activeBook) {
  if (!book) return;
  try {
    const chapters = await api(`/api/books/${encodeURIComponent(book.slug)}/chapters`);
    const content = [
      `LITERASI KITA`,
      `Judul: ${book.title}`,
      `Penulis: ${book.author}`,
      `Kategori: ${book.category_name}`,
      ``,
      book.description,
      ``,
      ...chapters.flatMap((chapter, index) => [
        `BAB ${index + 1}: ${chapter.title}`,
        ``,
        chapter.content,
        ``,
      ]),
    ].join("\r\n");
    const blob = new Blob([content], { type: "text/plain;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = `${book.slug}.txt`;
    anchor.style.display = "none";
    document.body.append(anchor);
    anchor.click();
    anchor.remove();
    window.setTimeout(() => URL.revokeObjectURL(url), 1000);
    toast("Naskah lengkap berhasil diunduh.");
  } catch (error) {
    toast(error.message, true);
  }
}

function populateCategoryOptions() {
  const select = $("#novel-category");
  if (select.options.length === state.categories.length + 1) return;
  select.replaceChildren(new Option("Pilih kategori", ""));
  state.categories.forEach((category) => select.add(new Option(category.name, category.id)));
}

async function addNovel(event) {
  event.preventDefault();
  const form = event.currentTarget;
  const submit = $("button[type='submit']", form);
  submit.disabled = true;
  try {
    await api("/api/books", {
      method: "POST",
      body: JSON.stringify(Object.fromEntries(new FormData(form))),
    });
    form.reset();
    state.query = "";
    state.category = "all";
    $("#search-input").value = "";
    state.books = await api("/api/books");
    renderHome();
    setPage("catalog");
    toast("Novel dan naskah lengkap berhasil disimpan.");
  } catch (error) {
    toast(error.message, true);
  } finally {
    submit.disabled = false;
  }
}

function debounce(callback, delay = 250) {
  let timer;
  return (...args) => {
    window.clearTimeout(timer);
    timer = window.setTimeout(() => callback(...args), delay);
  };
}

async function start() {
  try {
    const [categories, books] = await Promise.all([api("/api/categories"), api("/api/books")]);
    state.categories = categories;
    state.books = books;
    renderHome();
    renderCatalog();
  } catch (error) {
    toast(`Website gagal terhubung ke database: ${error.message}`, true);
    $("#recommendation-grid").innerHTML = '<div class="empty-state"><div><strong>Belum dapat terhubung</strong><p>Pastikan server Literasi Kita sedang berjalan.</p></div></div>';
  }
}

$$("[data-page]").forEach((button) => button.addEventListener("click", () => setPage(button.dataset.page)));
$("#search-input").addEventListener("input", debounce((event) => {
  state.query = event.target.value.trim();
  if (state.page !== "catalog") setPage("catalog");
  else renderCatalog();
}));
$("#sort-select").addEventListener("change", (event) => {
  state.sort = event.target.value;
  renderCatalog();
});
$("#menu-toggle").addEventListener("click", () => $("#sidebar").classList.add("open"));
$("#mobile-close").addEventListener("click", () => $("#sidebar").classList.remove("open"));
$("#profile-button").addEventListener("click", () => {
  setProfileOpen(!$("#profile-area").classList.contains("open"));
});
document.addEventListener("click", (event) => {
  if (!$("#profile-area").contains(event.target)) setProfileOpen(false);
});
$("#edit-profile").addEventListener("click", () => {
  setProfileOpen(false);
  setPage("profile");
  $("#profile-name").focus();
});
$("#dialog-close").addEventListener("click", () => $("#reader-dialog").close());
$("#reader-dialog").addEventListener("click", (event) => {
  if (event.target === $("#reader-dialog")) $("#reader-dialog").close();
});
$("#continue-reading").addEventListener("click", recordReading);
$("#download-book").addEventListener("click", () => downloadNovel());
$("#previous-chapter").addEventListener("click", () => moveChapter(-1));
$("#next-chapter").addEventListener("click", () => moveChapter(1));
$(".reader-content").addEventListener("scroll", updateReadingProgress, { passive: true });
$("#chapter-select").addEventListener("change", (event) => {
  const chapterIndex = Number(event.target.value);
  if (!Number.isInteger(chapterIndex) || chapterIndex < 0 || chapterIndex >= state.activeChapters.length) return;
  state.chapterIndex = chapterIndex;
  renderChapter();
});
$("#decrease-font").addEventListener("click", () => {
  state.readerFontSize = Math.max(15, state.readerFontSize - 1);
  $("#reader-dialog").style.setProperty("--reader-font-size", `${state.readerFontSize}px`);
});
$("#increase-font").addEventListener("click", () => {
  state.readerFontSize = Math.min(24, state.readerFontSize + 1);
  $("#reader-dialog").style.setProperty("--reader-font-size", `${state.readerFontSize}px`);
});
$("#reader-theme-toggle").addEventListener("click", (event) => {
  state.readerTheme = state.readerTheme === "paper" ? "night" : "paper";
  $("#reader-dialog").dataset.readerTheme = state.readerTheme;
  event.currentTarget.setAttribute("aria-pressed", String(state.readerTheme === "night"));
  event.currentTarget.textContent = state.readerTheme === "night" ? "Mode terang" : "Mode malam";
});
$("#novel-form").addEventListener("submit", addNovel);
$("#profile-form").addEventListener("submit", saveProfile);
document.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    $("#search-input").focus();
  }
  if (event.key === "Escape") setProfileOpen(false);
});

loadProfile();
start();
