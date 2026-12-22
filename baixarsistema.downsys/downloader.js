const DOWNSYS = {
  catalog: {
    android: {
      name: "Android",
      url: "https://source.android.com/"
    },
    ios: {
      name: "iOS",
      url: "https://support.apple.com/"
    },
    windows: {
      name: "Windows",
      url: "https://www.microsoft.com/software-download/"
    }
  },

  downloadSystem(system) {
    const item = this.catalog[system];

    if (!item) {
      alert("Sistema não encontrado!");
      return;
    }

    window.open(item.url, "_blank");
  }
};

window.DOWNSYS = DOWNSYS;
