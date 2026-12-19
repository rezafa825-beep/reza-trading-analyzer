from flask import Flask, request, jsonify, render_template_string
from recognize import recognize
import tempfile, os
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024
PAGE = """<!doctype html><html lang="id"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Chart OCR v0.3</title>
<style>body{background:#101722;color:#eee;font:16px system-ui;max-width:850px;margin:auto;padding:20px}button,input{font:inherit;padding:10px;margin:8px 0}pre{white-space:pre-wrap;overflow-wrap:anywhere}img{max-width:100%}</style>
<h1>Chart Recognition v0.3</h1><p>OCR lokal untuk header dan kandidat angka harga. Periksa hasil secara manual.</p>
<input type="file" id="file" accept="image/png,image/jpeg,image/webp"><button id="go">Baca screenshot</button><img id="preview" hidden><pre id="out">Belum ada hasil.</pre>
<script>
let f=document.getElementById('file'),out=document.getElementById('out'),im=document.getElementById('preview'),url;
f.onchange=()=>{if(url)URL.revokeObjectURL(url);if(f.files[0]){url=URL.createObjectURL(f.files[0]);im.src=url;im.hidden=false;}else im.hidden=true;out.textContent='Siap membaca.'};
document.getElementById('go').onclick=async()=>{if(!f.files[0])return;let d=new FormData();d.append('image',f.files[0]);out.textContent='Memproses...';try{let r=await fetch('/recognize',{method:'POST',body:d});out.textContent=JSON.stringify(await r.json(),null,2)}catch(e){out.textContent=String(e)}};
</script></html>"""
@app.get('/')
def home():
    return render_template_string(PAGE)
@app.post('/recognize')
def run_ocr():
    f = request.files.get('image')
    if not f:
        return jsonify(error='Pilih gambar.'), 400
    try:
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            path = tmp.name
            f.save(tmp)
        try:
            return jsonify(recognize(path))
        finally:
            os.unlink(path)
    except Exception as e:
        return jsonify(error=str(e)), 422
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
