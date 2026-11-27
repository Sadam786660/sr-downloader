from flask import Flask, request, send_file, send_from_directory
import subprocess, os, glob
app = Flask(__name__)
@app.route('/')
def home():
    return send_from_directory('.', 'index.html')
@app.route('/<path:p>')
def files(p):
    return send_from_directory('.', p)
@app.route('/download')
def dl():
    url = request.args.get('url')
    for f in glob.glob("dl.*"): 
        try: os.remove(f)
        except: pass
    subprocess.run(["yt-dlp", "-o", "dl.%(ext)s", url])
    files = glob.glob("dl.*")
    if files:
        return send_file(files[0], as_attachment=True)
    return "Download nahi hua, link check karo"
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
