from flask import Flask
from werkzeug.routing import PathConverter

app = Flask(__name__, static_folder=None)


class AnyPathConverter(PathConverter):
    regex = r'[^/][\s\S]*?'


app.url_map.converters['path'] = AnyPathConverter

METHODS = ['GET', 'HEAD', 'POST', 'PUT', 'DELETE', 'CONNECT', 'OPTIONS', 'TRACE', 'PATCH']


@app.route('/', defaults={'path': ''}, methods=METHODS)
@app.route('/<path:path>', methods=METHODS)
def hello_world(path):
    return 'Hello, World!\n'


if __name__ == '__main__':
    print('Server running at http://127.0.0.1:3000/', flush=True)
    app.run(host='127.0.0.1', port=3000)
