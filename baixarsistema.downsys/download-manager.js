const DownloadManager = {
  downloads: [],

  add(name, url) {
    const item = {
      name,
      url,
      status: "Aguardando"
    };

    this.downloads.push(item);
    this.show();
  },

  show() {
    const area = document.getElementById("downloads");

    if (!area) return;

    area.innerHTML = this.downloads.map(item =>
      `<p>${item.name} — ${item.status}</p>`
    ).join("");
  }
};

window.DOWNSYSDownloadManager = DownloadManager;
