import http.server
import ssl

# 設定 Port 為 443 (HTTPS 標準埠號)
server_address = ('0.0.0.0', 443)
httpd = http.server.HTTPServer(
    server_address, http.server.SimpleHTTPRequestHandler)

# 載入剛才 mkcert 產生的憑證
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
# 若檔名不同請自行修改
ctx.load_cert_chain(certfile='_wildcard.example.com.pem',
                    keyfile='_wildcard.example.com-key.pem')
httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)

print("Serving HTTPS on https://login.example.com ...")
httpd.serve_forever()
