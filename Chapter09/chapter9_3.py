from flask import Flask
from html import escape
app = Flask(__name__)

@app.route('/routers/<hostname>')
def router(hostname):
    return 'You are at %s' % escape(hostname)

@app.route('/routers/<hostname>/interface/<int:interface_number>')
def interface(hostname, interface_number):
    return 'You are at %s interface %d' % (escape(hostname), interface_number)

if __name__ == '__main__':
    app.run(host='127.0.0.1', debug=False)


