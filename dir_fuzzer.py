import urllib.request
import urllib.error

# Alvo autorizado (use apenas seu ambiente local, como OWASP Juice Shop, DVWA ou servidor de teste)
url_base = input("Digite a URL base do alvo (ex: http://127.0.0.1:8080): ").strip().rstrip("/")

if not url_base.startswith(("http://", "https://")):
    url_base = "http://" + url_base

# Mini wordlist embutida para testes rápidos em laboratório
wordlist = [
    "admin", "login", "dashboard", "painel", "backup", "backups",
    "config", "uploads", "arquivos", "teste", "dev", "api",
    "robots.txt", ".env", ".git", "phpmyadmin", "server-status"
]

print("-" * 60)
print(f"Iniciando enumeração de diretórios em: {url_base}")
print(f"Total de caminhos na wordlist: {len(wordlist)}")
print("-" * 60)

try:
    for palavra in wordlist:
        url_teste = f"{url_base}/{palavra}"
        requisicao = urllib.request.Request(
            url_teste,
            headers={"User-Agent": "DirFuzzerLab/1.0"}
        )
        try:
            with urllib.request.urlopen(requisicao, timeout=3) as resposta:
                codigo = resposta.getcode()
                print(f"[+] ENCONTRADO ({codigo}): {url_teste}")
        except urllib.error.HTTPError as e:
            # Códigos 401 (Não autorizado) e 403 (Proibido) indicam que o diretório EXISTE, mas é restrito
            if e.code in (401, 403):
                print(f"[!] RESTRITO   ({e.code}): {url_teste}")
        except urllib.error.URLError:
            pass

except KeyboardInterrupt:
    print("\n[!] Enumeração interrompida pelo usuário.")

print("-" * 60)
print("Enumeração concluída.")
