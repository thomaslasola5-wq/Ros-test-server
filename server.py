from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE'])
@app.route('/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def catch_all(path):
    print(f"=== NEW REQUEST: /{path} ===", flush=True)
    print("Headers:", dict(request.headers), flush=True)
    print("Params:", request.args.to_dict(), flush=True)
    print("Body:", request.get_data(as_text=True), flush=True)
    return {"status": "ok"}, 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
