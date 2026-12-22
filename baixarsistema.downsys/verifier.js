async function verificarArquivo(arquivo, hashEsperado) {
  const buffer = await arquivo.arrayBuffer();

  const hash = await crypto.subtle.digest(
    "SHA-256",
    buffer
  );

  const resultado = Array.from(new Uint8Array(hash))
    .map(byte => byte.toString(16).padStart(2, "0"))
    .join("");

  return resultado.toLowerCase() ===
    hashEsperado.toLowerCase();
}

window.DOWNSYSVerifier = {
  verificarArquivo
};
